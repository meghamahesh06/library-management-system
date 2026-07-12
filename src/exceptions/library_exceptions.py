"""
Custom exception hierarchy for the Library Management System.

Using specific exception types (instead of generic Exception/ValueError)
makes calling code able to catch and handle exact failure scenarios,
which is part of writing clean, extensible LLD-friendly code.
"""


class LibraryError(Exception):
    """Base class for all library-related errors."""


class BookNotFoundError(LibraryError):
    """Raised when a requested book does not exist in the catalog."""


class DuplicateBookError(LibraryError):
    """Raised when attempting to add a book with an ID that already exists."""


class BookNotAvailableError(LibraryError):
    """Raised when attempting to issue a book that is already issued."""


class BookNotIssuedError(LibraryError):
    """Raised when attempting to return a book that isn't currently issued."""


class MemberNotFoundError(LibraryError):
    """Raised when a requested member does not exist."""


class DuplicateMemberError(LibraryError):
    """Raised when attempting to register a member with an ID that already exists."""


class MemberBorrowLimitExceededError(LibraryError):
    """Raised when a member tries to borrow more books than their allowed limit."""
