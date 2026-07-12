"""
Unit tests covering the core functional requirements:
- add/manage books
- register/manage members
- issue a book
- return a book
- track available/issued status
- prevent issuing unavailable books
"""

import unittest

from src.repositories.in_memory_repositories import (
    InMemoryBookRepository,
    InMemoryMemberRepository,
    InMemoryIssueRecordRepository,
)
from src.services.catalog_service import CatalogService
from src.services.membership_service import MembershipService
from src.services.issue_service import IssueService
from src.models.enums import BookStatus
from src.exceptions.library_exceptions import (
    BookNotAvailableError,
    BookNotIssuedError,
    MemberBorrowLimitExceededError,
    DuplicateBookError,
    DuplicateMemberError,
    BookNotFoundError,
    MemberNotFoundError,
)


class LibraryManagementSystemTests(unittest.TestCase):
    def setUp(self):
        self.book_repo = InMemoryBookRepository()
        self.member_repo = InMemoryMemberRepository()
        self.issue_repo = InMemoryIssueRecordRepository()

        self.catalog = CatalogService(self.book_repo)
        self.membership = MembershipService(self.member_repo)
        self.issue_service = IssueService(self.book_repo, self.member_repo, self.issue_repo)

        self.catalog.add_book("B1", "isbn-1", "Clean Code", "Robert C. Martin")
        self.membership.register_member("M1", "Megha", "megha@example.com", max_books_allowed=1)

    def test_add_book_and_duplicate_prevention(self):
        self.assertEqual(len(self.catalog.list_all_books()), 1)
        with self.assertRaises(DuplicateBookError):
            self.catalog.add_book("B1", "isbn-1", "Clean Code", "Robert C. Martin")

    def test_register_member_and_duplicate_prevention(self):
        self.assertEqual(len(self.membership.list_all_members()), 1)
        with self.assertRaises(DuplicateMemberError):
            self.membership.register_member("M1", "Megha", "megha@example.com")

    def test_book_starts_available(self):
        book = self.catalog.get_book("B1")
        self.assertEqual(book.status, BookStatus.AVAILABLE)
        self.assertTrue(book.is_available())

    def test_issue_book_marks_it_issued(self):
        self.issue_service.issue_book("B1", "M1")
        book = self.catalog.get_book("B1")
        self.assertEqual(book.status, BookStatus.ISSUED)

    def test_prevent_issuing_unavailable_book(self):
        self.membership.register_member("M2", "Sarath", "sarath@example.com")
        self.issue_service.issue_book("B1", "M1")
        with self.assertRaises(BookNotAvailableError):
            self.issue_service.issue_book("B1", "M2")

    def test_return_book_marks_it_available_again(self):
        self.issue_service.issue_book("B1", "M1")
        self.issue_service.return_book("B1")
        book = self.catalog.get_book("B1")
        self.assertTrue(book.is_available())

    def test_return_book_not_issued_raises(self):
        with self.assertRaises(BookNotIssuedError):
            self.issue_service.return_book("B1")

    def test_member_borrow_limit_enforced(self):
        self.catalog.add_book("B2", "isbn-2", "Effective Java", "Joshua Bloch")
        self.issue_service.issue_book("B1", "M1")  # M1's limit is 1
        with self.assertRaises(MemberBorrowLimitExceededError):
            self.issue_service.issue_book("B2", "M1")

    def test_issuing_nonexistent_book_raises(self):
        with self.assertRaises(BookNotFoundError):
            self.issue_service.issue_book("does-not-exist", "M1")

    def test_issuing_to_nonexistent_member_raises(self):
        with self.assertRaises(MemberNotFoundError):
            self.issue_service.issue_book("B1", "does-not-exist")

    def test_returned_book_frees_member_slot(self):
        self.issue_service.issue_book("B1", "M1")
        self.issue_service.return_book("B1")
        member = self.membership.get_member("M1")
        self.assertTrue(member.can_borrow_more())


if __name__ == "__main__":
    unittest.main()
