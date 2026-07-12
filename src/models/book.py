"""Book entity."""

from src.models.enums import BookStatus


class Book:
    """
    Represents a single physical copy of a book in the library.

    Responsibility (SRP): Book only holds its own data and knows how to
    change its own status. It has no knowledge of members, issuing rules,
    or storage — that logic belongs to services/repositories.
    """

    def __init__(self, book_id: str, isbn: str, title: str, author: str):
        self.book_id = book_id
        self.isbn = isbn
        self.title = title
        self.author = author
        self.status = BookStatus.AVAILABLE

    def mark_issued(self) -> None:
        self.status = BookStatus.ISSUED

    def mark_available(self) -> None:
        self.status = BookStatus.AVAILABLE

    def is_available(self) -> bool:
        return self.status == BookStatus.AVAILABLE

    def __repr__(self) -> str:
        return (
            f"Book(id={self.book_id}, title='{self.title}', "
            f"author='{self.author}', status={self.status.value})"
        )
