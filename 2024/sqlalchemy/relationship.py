from __future__ import annotations

import hashlib
from typing import List

import sqlalchemy as sa
from sqlalchemy import select
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker,
)

db = sa.create_engine("sqlite:///:memory:")
Session = sessionmaker(bind=db)


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    auth: Mapped["UserAuth"] = relationship(
        "UserAuth", uselist=False, back_populates="user"
    )
    posts: Mapped[List["UserPost"]] = relationship(
        "UserPost", back_populates="user"
    )

    def __init__(self, username: str, email: str, password: str):
        super().__init__()
        self.auth = UserAuth(username=username, email=email)
        self.auth.set_password(password)

    def __repr__(self) -> str:
        return f"<User(username={self.auth.username}, email={self.auth.email})>"


class UserAuth(Base):
    __tablename__ = "user_auth"

    id: Mapped[int] = mapped_column(
        sa.ForeignKey("users.id"), primary_key=True, index=True, unique=True
    )
    username: Mapped[str] = mapped_column(sa.String)
    email: Mapped[str] = mapped_column(sa.String, unique=True)
    password_hash: Mapped[str] = mapped_column(sa.String)
    user: Mapped["User"] = relationship("User", back_populates="auth")

    def __init__(self, username: str, email: str):
        self.username = username
        self.email = email

    def set_password(self, password: str) -> None:
        self.password_hash = hashlib.sha256(password.encode()).hexdigest()

    def check_password(self, password: str) -> bool:
        return self.password_hash == hashlib.sha256(password.encode()).hexdigest()

    def __repr__(self) -> str:
        return f"<UserAuth(username={self.username}, email={self.email})>"


class UserPost(Base):
    __tablename__ = "user_posts"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        sa.ForeignKey("users.id"), nullable=False, index=True
    )
    content: Mapped[str] = mapped_column(sa.String)
    user: Mapped["User"] = relationship("User", back_populates="posts")

    def __repr__(self) -> str:
        return f"<UserPost(user={self.user}, content={self.content})>"


def main() -> None:
    Base.metadata.create_all(db)

    with Session.begin() as session:
        user = User(username="Arjan", email="Arjan@arjancodes.com", password="password")
        post = UserPost(content="Hello World!", user=user)
        session.add(user)
        session.add(post)

    with Session.begin() as session:
        user = session.execute(select(User)).scalar_one()

        print(user)
        print(user.auth)
        print(user.posts)

        print(f"Password check: {user.auth.check_password('password')}")
        print(f"Password check: {user.auth.check_password('wrongpassword')}")

        posts = session.execute(
            select(UserPost).where(UserPost.user_id == user.id)
        ).scalars().all()
        print(posts)


if __name__ == "__main__":
    main()
