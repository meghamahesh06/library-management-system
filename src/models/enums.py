"""Enumerations used across the Library Management System."""

from enum import Enum


class BookStatus(Enum):
    """Represents whether a physical copy of a book is available or issued."""

    AVAILABLE = "AVAILABLE"
    ISSUED = "ISSUED"
