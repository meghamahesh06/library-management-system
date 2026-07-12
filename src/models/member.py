"""Member entity."""


class Member:
    """
    Represents a library member.

    Responsibility (SRP): Member only tracks its own identity and which
    books it currently holds. It does not decide issuing rules itself —
    that belongs to IssueService.
    """

    def __init__(self, member_id: str, name: str, email: str, max_books_allowed: int = 3):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.max_books_allowed = max_books_allowed
        self.borrowed_book_ids: set[str] = set()

    def can_borrow_more(self) -> bool:
        return len(self.borrowed_book_ids) < self.max_books_allowed

    def add_borrowed_book(self, book_id: str) -> None:
        self.borrowed_book_ids.add(book_id)

    def remove_borrowed_book(self, book_id: str) -> None:
        self.borrowed_book_ids.discard(book_id)

    def __repr__(self) -> str:
        return (
            f"Member(id={self.member_id}, name='{self.name}', "
            f"borrowed={len(self.borrowed_book_ids)}/{self.max_books_allowed})"
        )
