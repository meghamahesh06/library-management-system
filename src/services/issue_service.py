"""IssueService — the 'Issue/Return Service' from the requirements."""

import uuid
from typing import List

from src.models.issue_record import IssueRecord
from src.repositories.interfaces import BookRepository, MemberRepository, IssueRecordRepository
from src.exceptions.library_exceptions import (
    BookNotFoundError,
    MemberNotFoundError,
    BookNotAvailableError,
    BookNotIssuedError,
    MemberBorrowLimitExceededError,
)


class IssueService:
    """
    Orchestrates issuing and returning books.

    Responsibility (SRP): this is the only class that knows the *rules*
    of issuing/returning (availability checks, borrow limits, status
    transitions). It coordinates Book, Member, and IssueRecord but does
    not manage their storage itself — it delegates to the injected
    repositories (DIP), keeping each class's responsibility narrow.
    """

    def __init__(self, book_repository: BookRepository,
                 member_repository: MemberRepository,
                 issue_record_repository: IssueRecordRepository):
        self._book_repository = book_repository
        self._member_repository = member_repository
        self._issue_record_repository = issue_record_repository

    def issue_book(self, book_id: str, member_id: str) -> IssueRecord:
        book = self._book_repository.get_by_id(book_id)
        if book is None:
            raise BookNotFoundError(f"Book with id '{book_id}' was not found.")

        member = self._member_repository.get_by_id(member_id)
        if member is None:
            raise MemberNotFoundError(f"Member with id '{member_id}' was not found.")

        # Prevent issuing unavailable books.
        if not book.is_available():
            raise BookNotAvailableError(f"Book '{book.title}' is currently issued.")

        if not member.can_borrow_more():
            raise MemberBorrowLimitExceededError(
                f"Member '{member.name}' has reached their borrow limit "
                f"({member.max_books_allowed})."
            )

        record = IssueRecord(
            record_id=str(uuid.uuid4()),
            book_id=book_id,
            member_id=member_id,
        )
        self._issue_record_repository.add(record)

        book.mark_issued()
        member.add_borrowed_book(book_id)

        return record

    def return_book(self, book_id: str) -> IssueRecord:
        book = self._book_repository.get_by_id(book_id)
        if book is None:
            raise BookNotFoundError(f"Book with id '{book_id}' was not found.")

        record = self._issue_record_repository.get_open_record_for_book(book_id)
        if record is None:
            raise BookNotIssuedError(f"Book '{book.title}' is not currently issued.")

        member = self._member_repository.get_by_id(record.member_id)

        record.close()
        book.mark_available()
        if member is not None:
            member.remove_borrowed_book(book_id)

        return record

    def list_open_issues(self) -> List[IssueRecord]:
        return [r for r in self._issue_record_repository.get_all() if r.is_open()]
