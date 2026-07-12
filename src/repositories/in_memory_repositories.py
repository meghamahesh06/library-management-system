"""
In-memory implementations of the repository interfaces.

These are concrete, swappable implementations. If the project later needs
a database, you'd add e.g. SqlBookRepository(BookRepository) implementing
the same interface — no service-layer code would need to change.
"""

from typing import List, Optional

from src.models.book import Book
from src.models.member import Member
from src.models.issue_record import IssueRecord
from src.repositories.interfaces import (
    BookRepository,
    MemberRepository,
    IssueRecordRepository,
)


class InMemoryBookRepository(BookRepository):
    def __init__(self):
        self._books: dict[str, Book] = {}

    def add(self, book: Book) -> None:
        self._books[book.book_id] = book

    def get_by_id(self, book_id: str) -> Optional[Book]:
        return self._books.get(book_id)

    def get_all(self) -> List[Book]:
        return list(self._books.values())

    def remove(self, book_id: str) -> None:
        self._books.pop(book_id, None)

    def exists(self, book_id: str) -> bool:
        return book_id in self._books


class InMemoryMemberRepository(MemberRepository):
    def __init__(self):
        self._members: dict[str, Member] = {}

    def add(self, member: Member) -> None:
        self._members[member.member_id] = member

    def get_by_id(self, member_id: str) -> Optional[Member]:
        return self._members.get(member_id)

    def get_all(self) -> List[Member]:
        return list(self._members.values())

    def exists(self, member_id: str) -> bool:
        return member_id in self._members


class InMemoryIssueRecordRepository(IssueRecordRepository):
    def __init__(self):
        self._records: dict[str, IssueRecord] = {}

    def add(self, record: IssueRecord) -> None:
        self._records[record.record_id] = record

    def get_by_id(self, record_id: str) -> Optional[IssueRecord]:
        return self._records.get(record_id)

    def get_open_record_for_book(self, book_id: str) -> Optional[IssueRecord]:
        for record in self._records.values():
            if record.book_id == book_id and record.is_open():
                return record
        return None

    def get_all(self) -> List[IssueRecord]:
        return list(self._records.values())
