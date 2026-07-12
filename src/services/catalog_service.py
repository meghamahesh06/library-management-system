"""CatalogService — the 'Library/Catalog' entity from the requirements."""

from typing import List

from src.models.book import Book
from src.repositories.interfaces import BookRepository
from src.exceptions.library_exceptions import BookNotFoundError, DuplicateBookError


class CatalogService:
    """
    Owns all book-catalog operations: adding, removing, searching, and
    checking availability.

    Responsibility (SRP): CatalogService only manages the catalog of books.
    It knows nothing about members or issuing rules — that's IssueService's
    job. It depends on BookRepository (an abstraction), not a concrete
    storage class, which is Dependency Inversion in action.
    """

    def __init__(self, book_repository: BookRepository):
        self._book_repository = book_repository

    def add_book(self, book_id: str, isbn: str, title: str, author: str) -> Book:
        if self._book_repository.exists(book_id):
            raise DuplicateBookError(f"Book with id '{book_id}' already exists.")
        book = Book(book_id=book_id, isbn=isbn, title=title, author=author)
        self._book_repository.add(book)
        return book

    def remove_book(self, book_id: str) -> None:
        self._get_book_or_raise(book_id)
        self._book_repository.remove(book_id)

    def get_book(self, book_id: str) -> Book:
        return self._get_book_or_raise(book_id)

    def list_all_books(self) -> List[Book]:
        return self._book_repository.get_all()

    def list_available_books(self) -> List[Book]:
        return [b for b in self._book_repository.get_all() if b.is_available()]

    def search_by_title(self, title_query: str) -> List[Book]:
        query = title_query.lower()
        return [b for b in self._book_repository.get_all() if query in b.title.lower()]

    def search_by_author(self, author_query: str) -> List[Book]:
        query = author_query.lower()
        return [b for b in self._book_repository.get_all() if query in b.author.lower()]

    def _get_book_or_raise(self, book_id: str) -> Book:
        book = self._book_repository.get_by_id(book_id)
        if book is None:
            raise BookNotFoundError(f"Book with id '{book_id}' was not found.")
        return book
