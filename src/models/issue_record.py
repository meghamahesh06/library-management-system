"""IssueRecord entity — tracks the lifecycle of a single book loan."""

from datetime import datetime, timedelta
from typing import Optional


class IssueRecord:
    """
    Represents one issue transaction: a book lent to a member.

    Responsibility (SRP): purely a data holder for the transaction plus
    small helpers to close (return) itself. IssueService decides *when*
    to create/close these; IssueRecord doesn't reach into repositories.
    """

    DEFAULT_LOAN_PERIOD_DAYS = 14

    def __init__(self, record_id: str, book_id: str, member_id: str,
                 issue_date: Optional[datetime] = None):
        self.record_id = record_id
        self.book_id = book_id
        self.member_id = member_id
        self.issue_date = issue_date or datetime.now()
        self.due_date = self.issue_date + timedelta(days=self.DEFAULT_LOAN_PERIOD_DAYS)
        self.return_date: Optional[datetime] = None

    def close(self, return_date: Optional[datetime] = None) -> None:
        self.return_date = return_date or datetime.now()

    def is_open(self) -> bool:
        return self.return_date is None

    def is_overdue(self, as_of: Optional[datetime] = None) -> bool:
        reference = as_of or datetime.now()
        return self.is_open() and reference > self.due_date

    def __repr__(self) -> str:
        status = "OPEN" if self.is_open() else "RETURNED"
        return (
            f"IssueRecord(id={self.record_id}, book={self.book_id}, "
            f"member={self.member_id}, status={status})"
        )
