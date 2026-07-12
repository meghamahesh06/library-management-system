"""MembershipService — registers and manages library members."""

from typing import List

from src.models.member import Member
from src.repositories.interfaces import MemberRepository
from src.exceptions.library_exceptions import MemberNotFoundError, DuplicateMemberError


class MembershipService:
    """
    Owns all member-management operations.

    Responsibility (SRP): only concerned with member registration/lookup.
    Depends on MemberRepository abstraction (DIP), same pattern as
    CatalogService.
    """

    def __init__(self, member_repository: MemberRepository):
        self._member_repository = member_repository

    def register_member(self, member_id: str, name: str, email: str,
                         max_books_allowed: int = 3) -> Member:
        if self._member_repository.exists(member_id):
            raise DuplicateMemberError(f"Member with id '{member_id}' already exists.")
        member = Member(member_id=member_id, name=name, email=email,
                         max_books_allowed=max_books_allowed)
        self._member_repository.add(member)
        return member

    def get_member(self, member_id: str) -> Member:
        member = self._member_repository.get_by_id(member_id)
        if member is None:
            raise MemberNotFoundError(f"Member with id '{member_id}' was not found.")
        return member

    def list_all_members(self) -> List[Member]:
        return self._member_repository.get_all()
