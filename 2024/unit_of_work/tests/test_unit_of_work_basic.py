from __future__ import annotations
from unit_of_work_basic import UnitOfWork, User


def test__unit_of_work__registers_new_user__success() -> None:
    uow = UnitOfWork()
    uow.register_new(User("alice"))
    assert len(uow.new_users) == 1
