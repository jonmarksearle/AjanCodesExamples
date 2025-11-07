from __future__ import annotations

import sqlalchemy as sa
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

db = sa.create_engine("sqlite:///:memory:")
Session = sessionmaker(bind=db)


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(sa.String)
    email: Mapped[str] = mapped_column(sa.String)

    def __repr__(self) -> str:
        return f"<User(id={self.id}, username={self.username}, email={self.email})>"


def main() -> None:
    Base.metadata.create_all(db)
    user = User(username="Arjan", email="Arjan@arjancodes.com")

    with Session() as session:
        session.add(user)
        session.commit()
        print(session.query(User).all())


if __name__ == "__main__":
    main()
