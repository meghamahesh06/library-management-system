# Library Management System — Low-Level Design (LLD)

## 1. Overview

A Python implementation of a Library Management System, built as an
LLD exercise. It models real-world library operations — cataloging
books, registering members, and issuing/returning books — using clean
object-oriented design, SOLID principles, and a clear separation of
responsibilities between models, repositories, and services.

## 2. Problem Statement

Design and implement a Library Management System that supports:

- Adding and managing books in the library
- Registering and managing members
- Issuing a book to a member
- Returning a book
- Tracking whether a book is available or issued
- Preventing issuing of unavailable books

## 3. Design

### 3.1 Architecture

The code is organized in three layers:

```
Models          -> plain data + minimal self-contained behaviour
Repositories    -> storage abstraction (interface) + in-memory implementation
Services        -> business rules / use cases, depend only on repository interfaces
```

```
main.py  (composition root — wires everything together)
   |
   v
Services (CatalogService, MembershipService, IssueService)
   |
   v
Repository Interfaces (BookRepository, MemberRepository, IssueRecordRepository)
   |
   v
In-Memory Repository Implementations
   |
   v
Models (Book, Member, IssueRecord)
```

Services never talk to storage directly — they depend on repository
*interfaces*, not concrete classes. This is Dependency Inversion in
practice: swapping `InMemoryBookRepository` for a future
`SqlBookRepository` would require zero changes to `CatalogService`.

### 3.2 Why this design

- **Single Responsibility** — each class does exactly one thing:
  `Book`/`Member`/`IssueRecord` hold data, `CatalogService` manages the
  book catalog, `MembershipService` manages members, `IssueService`
  owns the issuing/return rules, and repositories only handle storage.
- **Open/Closed** — new repository backends or new book-lookup
  strategies can be added by creating new classes that implement the
  existing interfaces, without modifying existing service code.
- **Liskov Substitution** — any `BookRepository` implementation (in-memory,
  SQL, file-based, ...) can be substituted wherever `BookRepository` is
  expected, since all implementations honor the same interface contract.
- **Interface Segregation** — `BookRepository`, `MemberRepository`, and
  `IssueRecordRepository` are separate, focused interfaces rather than
  one bloated "repository" interface.
- **Dependency Inversion** — `CatalogService`, `MembershipService`, and
  `IssueService` depend on repository *abstractions* (injected via the
  constructor), not concrete in-memory classes. `main.py` is the only
  place that wires concrete implementations in.
- **Custom exceptions** (`BookNotAvailableError`, `MemberBorrowLimitExceededError`,
  etc.) make failure states explicit and independently catchable,
  instead of relying on generic exceptions or boolean return codes.

### 3.3 Key Classes and Responsibilities

| Class | Layer | Responsibility |
|---|---|---|
| `Book` | model | Holds book data (id, isbn, title, author) and its own `BookStatus`; can mark itself issued/available. |
| `Member` | model | Holds member data and the set of book IDs currently borrowed; knows whether it can borrow more. |
| `IssueRecord` | model | Represents one loan transaction (issue date, due date, return date); can close itself. |
| `BookStatus` (enum) | model | `AVAILABLE` / `ISSUED`. |
| `BookRepository` / `MemberRepository` / `IssueRecordRepository` | repository (interface) | Define storage operations, decoupled from business logic. |
| `InMemoryBookRepository` / `InMemoryMemberRepository` / `InMemoryIssueRecordRepository` | repository (impl) | In-memory dict-backed storage. |
| `CatalogService` | service | Add/remove/search books; the "Library/Catalog" from the requirements. |
| `MembershipService` | service | Register members, look them up. |
| `IssueService` | service | Issue/return books; enforces availability and per-member borrow limits — the "Issue/Return Service" from the requirements. |
| `LibraryError` and subclasses | exceptions | Specific, catchable failure states (e.g. `BookNotAvailableError`, `BookNotFoundError`, `MemberBorrowLimitExceededError`). |

### 3.4 Core Flow: Issuing a Book

1. `IssueService.issue_book(book_id, member_id)` looks up the book and
   member via their repositories.
2. If the book doesn't exist → `BookNotFoundError`.
3. If the member doesn't exist → `MemberNotFoundError`.
4. If the book is already issued → `BookNotAvailableError` (this is the
   "prevent issuing unavailable books" requirement).
5. If the member has hit their borrow limit → `MemberBorrowLimitExceededError`.
6. Otherwise, an `IssueRecord` is created, the book is marked `ISSUED`,
   and the member's borrowed set is updated.

Returning a book (`IssueService.return_book`) reverses this: it finds
the open `IssueRecord` for that book, closes it, marks the book
`AVAILABLE` again, and frees up the member's slot. Attempting to
return a book with no open issue record raises `BookNotIssuedError`.

## 4. Project Structure

```
library-management-system/
├── main.py                          # Runnable demo (composition root)
├── src/
│   ├── models/
│   │   ├── enums.py                 # BookStatus
│   │   ├── book.py                  # Book
│   │   ├── member.py                # Member
│   │   └── issue_record.py          # IssueRecord
│   ├── repositories/
│   │   ├── interfaces.py            # Repository abstractions (ABCs)
│   │   └── in_memory_repositories.py# In-memory implementations
│   ├── services/
│   │   ├── catalog_service.py       # Book catalog management
│   │   ├── membership_service.py    # Member management
│   │   └── issue_service.py         # Issue / return business logic
│   └── exceptions/
│       └── library_exceptions.py    # Custom exception hierarchy
├── tests/
│   └── test_library.py              # Unit tests for all core flows
└── README.md
```

## 5. How to Run

**Requirements:** Python 3.9+ (no external dependencies).

Clone the repo and run from the project root:

```bash
git clone <this-repo-url>
cd library-management-system

# Run the demo
python3 main.py

# Run the tests
python3 -m unittest discover -s tests -v
```

The demo script (`main.py`) walks through: adding books, registering
members, issuing books, hitting the guard rails (issuing an already-
issued book, exceeding a member's borrow limit), returning a book, and
attempting an invalid return — printing the result of each step.

## 6. Possible Extensions

- Persist data with a real database by adding new repository
  implementations (no service code changes needed, per DIP/OCP).
- Add fine calculation for overdue books using `IssueRecord.is_overdue()`,
  which is already tracked but not yet billed.
- Add a `ReservationService` for members to reserve a currently-issued
  book, notified when it becomes available.
- Add a thin CLI or REST API layer on top of the existing services.
