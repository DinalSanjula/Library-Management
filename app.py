from service import LibraryService, LibraryError
from repositories import InMemoryMemberRepository, InMemoryBookRepository, InMemoryLoanRepository

# initialize repositories and service
library_service = LibraryService(
    books=InMemoryBookRepository(),
    members=InMemoryMemberRepository(),
    loans=InMemoryLoanRepository(),
)


def list_books():
    """Show every book in inventory."""
    books = library_service.list_all_books()
    if not books:
        print("No books in the library.\n")
        return
    for book in books:
        status = "Available" if book.is_available() else f"Out by {book.book_lend_member_id}"
        print(
            f"Book_id: {book.book_id} | Title: {book.title} | Author: {book.author} | Year: {book.year} | Status: {status}"
        )
    print()


def add_book():
    book_id = input("Enter book id: ")
    title = input("Enter book title: ")
    author = input("Enter book author: ")
    year = input("Enter published year: ")
    try:
        library_service.add_book(book_id, title, author, year)
        print(f"Book '{title}' added successfully!\n")
    except LibraryError as e:
        print(e, "\n")


def add_member():
    member_id = input("Enter member id: ")
    name = input("Enter member name: ")
    try:
        library_service.register_member(member_id, name)
        print(f"Member '{name}' added successfully!\n")
    except LibraryError as e:
        print(e, "\n")


def borrow_book():
    loan_id = input("Enter loan id: ")
    book_id = input("Enter book id: ")
    member_id = input("Enter member id: ")
    try:
        library_service.borrow_book(loan_id, book_id, member_id)
        print(f"Book {book_id} borrowed to member {member_id}.\n")
    except LibraryError as e:
        print(e, "\n")


def return_book():
    loan_id = input("Enter loan id: ")
    try:
        library_service.return_book(loan_id)
        print(f"Loan {loan_id} returned successfully.\n")
    except LibraryError as e:
        print(e, "\n")


def list_members():
    members = library_service.list_all_members()
    if not members:
        print("No registered members.\n")
        return
    for m in members:
        print(f"Member_id: {m.member_id} | Name: {m.name}")
    print()


def list_loans():
    loans = library_service.list_all_loans(active_only=True)
    if not loans:
        print("No active loans.\n")
        return
    for loan in loans:
        print(
            f"Loan: {loan.loan_id} | Book: {loan.book_id} | Member: {loan.member_id} | Borrowed at: {loan.borrowed_at}"
        )
    print()


if __name__ == "__main__":
    while True:
        print("""
        Library Management System
        -------------------------
        1. List Books
        2. Add Book
        3. Add Member
        4. Borrow Book
        5. Return Book
        6. List Members
        7. List Active Loans
        8. Exit
        """)

        choice = input("Enter your choice: ")
        if choice == "1":
            list_books()
        elif choice == "2":
            add_book()
        elif choice == "3":
            add_member()
        elif choice == "4":
            borrow_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            list_members()
        elif choice == "7":
            list_loans()
        elif choice == "8":
            print("Thank you for using the Library System!")
            break
        else:
            print("Enter a valid choice!\n")
