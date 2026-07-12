from src.repositories.in_memory_repositories import (
    InMemoryBookRepository,
    InMemoryMemberRepository,
    InMemoryIssueRecordRepository,
)
from src.services.catalog_service import CatalogService
from src.services.membership_service import MembershipService
from src.services.issue_service import IssueService
from src.exceptions.library_exceptions import LibraryError


def main():
    book_repo = InMemoryBookRepository()
    member_repo = InMemoryMemberRepository()
    issue_repo = InMemoryIssueRecordRepository()

    catalog = CatalogService(book_repo)
    membership = MembershipService(member_repo)
    issue_service = IssueService(book_repo, member_repo, issue_repo)

    print("=== Adding books to catalog ===")
    catalog.add_book("B1", "978-0132350884", "Clean Code", "Robert C. Martin")
    catalog.add_book("B2", "978-0201633610", "Design Patterns", "Gang of Four")
    catalog.add_book("B3", "978-0134685991", "Effective Java", "Joshua Bloch")
    for book in catalog.list_all_books():
        print(" ", book)

    print("\n=== Registering members ===")
    membership.register_member("M1", "Megha", "megha@example.com", max_books_allowed=2)
    membership.register_member("M2", "Sarath", "sarath@example.com")
    for member in membership.list_all_members():
        print(" ", member)

    print("\n=== Issuing books ===")
    record1 = issue_service.issue_book("B1", "M1")
    print(f"  Issued: {record1}")
    record2 = issue_service.issue_book("B2", "M1")
    print(f"  Issued: {record2}")

    print("\n=== Attempting to issue an already-issued book (should fail) ===")
    try:
        issue_service.issue_book("B1", "M2")
    except LibraryError as e:
        print(f"  Blocked as expected -> {e}")

    print("\n=== Attempting to exceed member borrow limit (should fail) ===")
    try:
        issue_service.issue_book("B3", "M1")  # M1's limit is 2
    except LibraryError as e:
        print(f"  Blocked as expected -> {e}")

    print("\n=== Current catalog status ===")
    for book in catalog.list_all_books():
        print(" ", book)

    print("\n=== Returning a book ===")
    returned = issue_service.return_book("B1")
    print(f"  Returned: {returned}")

    print("\n=== Attempting to return a book that isn't issued (should fail) ===")
    try:
        issue_service.return_book("B1")
    except LibraryError as e:
        print(f"  Blocked as expected -> {e}")

    print("\n=== Catalog status after return ===")
    for book in catalog.list_all_books():
        print(" ", book)

    print("\n=== Searching catalog ===")
    print("  Search 'design':", catalog.search_by_title("design"))

    print("\n=== Open issues remaining ===")
    for record in issue_service.list_open_issues():
        print(" ", record)


if __name__ == "__main__":
    main()
