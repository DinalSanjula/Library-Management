import pytest
from datetime import datetime

from service import LibraryService, LibraryError
from repositories import InMemoryBookRepository, InMemoryMemberRepository, InMemoryLoanRepository
from models import Book, Member, Loan


def setup_library():
    return LibraryService(
        books=InMemoryBookRepository(),
        members=InMemoryMemberRepository(),
        loans=InMemoryLoanRepository(),
    )


def test_add_and_list_books():
    lib = setup_library()
    assert lib.list_all_books() == []
    lib.add_book("b1", "Title1", "Author", "2020")
    books = lib.list_all_books()
    assert len(books) == 1
    assert books[0].title == "Title1"


def test_duplicate_book_error():
    lib = setup_library()
    lib.add_book("b1", "Title1", "Author", "2020")
    with pytest.raises(LibraryError):
        lib.add_book("b1", "Title1", "Author", "2020")


def test_register_member_and_list():
    lib = setup_library()
    assert lib.list_all_members() == []
    lib.register_member("m1", "Alice")
    members = lib.list_all_members()
    assert len(members) == 1
    assert members[0].name == "Alice"


def test_duplicate_member_error():
    lib = setup_library()
    lib.register_member("m1", "Alice")
    with pytest.raises(LibraryError):
        lib.register_member("m1", "Alice")


def test_borrow_and_return_cycle():
    lib = setup_library()
    lib.add_book("b1", "Title1", "Author", "2020")
    lib.register_member("m1", "Alice")

    loan = lib.borrow_book("l1", "b1", "m1")
    assert loan.loan_id == "l1"
    assert not lib.books.get_by_id("b1").is_available()
    # loan should appear in active list
    assert len(lib.list_all_loans()) == 1

    returned = lib.return_book("l1")
    assert returned.returend_at is not None
    assert lib.books.get_by_id("b1").is_available()
    assert lib.list_all_loans() == []


def test_borrow_errors():
    lib = setup_library()
    lib.add_book("b1", "Title1", "Author", "2020")
    lib.register_member("m1", "Alice")
    lib.borrow_book("l1", "b1", "m1")
    # book not available
    with pytest.raises(LibraryError):
        lib.borrow_book("l2", "b1", "m1")
    # non-existent book/member
    with pytest.raises(LibraryError):
        lib.borrow_book("l3", "b2", "m1")
    with pytest.raises(LibraryError):
        lib.borrow_book("l4", "b1", "m2")


def test_return_errors():
    lib = setup_library()
    with pytest.raises(LibraryError):
        lib.return_book("nonexistent")
    lib.add_book("b1", "Title1", "Author", "2020")
    lib.register_member("m1", "Alice")
    lib.borrow_book("l1", "b1", "m1")
    lib.return_book("l1")
    with pytest.raises(LibraryError):
        lib.return_book("l1")
