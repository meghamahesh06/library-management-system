"""
Repository interfaces (abstractions).

These abstract base classes define *what* storage operations are needed,
not *how* they're implemented. Services depend only on these interfaces
(Dependency Inversion Principle), so the storage backend can be swapped
(in-memory, SQL, file, etc.) without touching any service code — this is
also what keeps the design Open/Closed for extension.
"""

from abc import ABC, abstractmethod
from typing import List, Optional

from src.models.book import Book
from src.models.member import Member
from src.models.issue_record import IssueRecord


class BookRepository(ABC):
    @abstractmethod
    def add(self, book: Book) -> None: ...

    @abstractmethod
    def get_by_id(self, book_id: str) -> Optional[Book]: ...

    @abstractmethod
    def get_all(self) -> List[Book]: ...

    @abstractmethod
    def remove(self, book_id: str) -> None: ...

    @abstractmethod
    def exists(self, book_id: str) -> bool: ...


class MemberRepository(ABC):
    @abstractmethod
    def add(self, member: Member) -> None: ...

    @abstractmethod
    def get_by_id(self, member_id: str) -> Optional[Member]: ...

    @abstractmethod
    def get_all(self) -> List[Member]: ...

    @abstractmethod
    def exists(self, member_id: str) -> bool: ...


class IssueRecordRepository(ABC):
    @abstractmethod
    def add(self, record: IssueRecord) -> None: ...

    @abstractmethod
    def get_by_id(self, record_id: str) -> Optional[IssueRecord]: ...

    @abstractmethod
    def get_open_record_for_book(self, book_id: str) -> Optional[IssueRecord]: ...

    @abstractmethod
    def get_all(self) -> List[IssueRecord]: ...
