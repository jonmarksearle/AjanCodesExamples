from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from typing import Optional, Self, Type

import inject
import pydantic
from inject import Binder
from pydantic import BaseModel


class Blog(BaseModel):
    title: str = pydantic.Field(min_length=1, max_length=100)
    content: str = pydantic.Field(min_length=1, max_length=1000)
    post_id: Optional[int] = pydantic.Field(default=None, ge=1)


def _resolve_cursor(cursor: sqlite3.Cursor | None) -> sqlite3.Cursor:
    return cursor if cursor is not None else inject.instance(sqlite3.Cursor)


@dataclass
class Repository[ModelType: Blog]:
    create_table_sql: str
    create_new_sql: str
    get_sql: str
    update_sql: str
    delete_sql: str
    all_sql: str
    model: Type[ModelType]

    def create_table(self, cursor: sqlite3.Cursor | None = None) -> Self:
        cur = _resolve_cursor(cursor)
        cur.execute(self.create_table_sql)
        cur.connection.commit()
        return self

    def create_new(self, model: ModelType, cursor: sqlite3.Cursor | None = None) -> ModelType:
        cur = _resolve_cursor(cursor)
        cur.execute(self.create_new_sql, model.model_dump())
        cur.connection.commit()
        model.post_id = cur.lastrowid
        return model

    def get(self, post_id: int, cursor: sqlite3.Cursor | None = None) -> ModelType | None:
        cur = _resolve_cursor(cursor)
        cur.execute(self.get_sql, {"post_id": post_id})
        row = cur.fetchone()
        if row is None:
            return None
        return self.model.model_validate(dict(row))

    def update(self, model: ModelType, cursor: sqlite3.Cursor | None = None) -> ModelType:
        cur = _resolve_cursor(cursor)
        cur.execute(self.update_sql, model.model_dump())
        cur.connection.commit()
        return model

    def delete(self, post_id: int, cursor: sqlite3.Cursor | None = None) -> None:
        cur = _resolve_cursor(cursor)
        cur.execute(self.delete_sql, {"post_id": post_id})
        cur.connection.commit()

    def all(self, cursor: sqlite3.Cursor | None = None) -> list[ModelType]:
        cur = _resolve_cursor(cursor)
        cur.execute(self.all_sql)
        rows = cur.fetchall()
        return list(map(self.model.model_validate, map(dict, rows)))


@dataclass
class BlogRepository(Repository[Blog]):
    create_table_sql: str = """CREATE TABLE IF NOT EXISTS blogs (
        post_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        content TEXT NOT NULL
    )"""
    create_new_sql: str = "INSERT INTO blogs (title, content) VALUES (:title, :content)"
    get_sql: str = "SELECT * FROM blogs WHERE post_id = :post_id"
    update_sql: str = (
        "UPDATE blogs SET title = :title, content = :content WHERE post_id = :post_id"
    )
    delete_sql: str = "DELETE FROM blogs WHERE post_id = :post_id"
    all_sql: str = "SELECT * FROM blogs"
    model: Type[Blog] = Blog


def get_repo() -> BlogRepository:
    return inject.instance(BlogRepository)


def create_table(repo: BlogRepository | None = None) -> None:
    (repo or get_repo()).create_table()


def create_blog(title: str, content: str, repo: BlogRepository | None = None) -> Blog:
    return (repo or get_repo()).create_new(Blog(title=title, content=content))


def get_blog(post_id: int, repo: BlogRepository | None = None) -> Blog | None:
    return (repo or get_repo()).get(post_id)


def update_blog(
    post_id: int, title: str, content: str, repo: BlogRepository | None = None
) -> Blog:
    return (repo or get_repo()).update(Blog(post_id=post_id, title=title, content=content))


def delete_blog(post_id: int, repo: BlogRepository | None = None) -> None:
    (repo or get_repo()).delete(post_id)


def all_blogs(repo: BlogRepository | None = None) -> list[Blog]:
    return (repo or get_repo()).all()


def init(db: sqlite3.Connection) -> None:
    def configure(binder: Binder) -> None:
        binder.bind(sqlite3.Connection, db)
        binder.bind_to_provider(sqlite3.Cursor, db.cursor)
        binder.bind(BlogRepository, BlogRepository())

    inject.configure(configure)


def main() -> None:
    DATABASE_URL = ":memory:"

    db = sqlite3.connect(DATABASE_URL)
    db.row_factory = sqlite3.Row

    init(db)

    create_table()

    create_blog("Hello", "World")
    post = get_blog(1)
    assert post is not None and post.title == "Hello"
    assert post is not None and post.content == "World"
    assert post is not None and post.post_id == 1

    update_blog(1, "Goodbye", "World")
    post = get_blog(1)
    assert post is not None and post.title == "Goodbye"
    assert post is not None and post.content == "World"
    assert post is not None and post.post_id == 1

    delete_blog(1)
    post = get_blog(1)
    assert post is None, post

    create_blog("Hello", "World")
    create_blog("Goodbye", "World")
    posts = all_blogs()
    assert len(posts) == 2, len(posts)


if __name__ == "__main__":
    main()
