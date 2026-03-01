from dataclasses import dataclass
from models import Book,Member,Loan
from repositories import BookRepository,MemberRepository,LoanRepository
from datetime import datetime

class LibraryError(Exception):
    pass


@dataclass
class LibraryService:

    books:BookRepository
    members:MemberRepository
    loans:LoanRepository

    def add_book(self,book_id:str,tittle:str,author:str,year:str) -> Book :

        if self.books.get_by_id(book_id) is not None:
            raise LibraryError(f"Book already Exists with book id - {book_id}")

        book = Book(book_id,tittle,author,year)#creating a book
        self.books.add(book)
        return book

    def register_member(self,member_id:str,name:str) -> Member:

        if self.members.get_member_by_id(member_id) is not None:
            raise  LibraryError(f"Member already registered with - {member_id}")

        member = Member(member_id,name)
        self.members.add_member(member)
        return member

    def list_all_books(self):
        return self.books.list_all_books()

    def list_all_members(self):
        return self.members.list_all_member()

    def list_all_loans(self, active_only: bool = True):
        """Return loans; if active_only, filter out returned loans."""
        loans = self.loans.list_all_loans()
        if active_only:
            return [loan for loan in loans if loan.is_active()]
        return loans

    def borrow_book(self,loan_id:str,book_id:str,member_id:str):

        if self.books.get_by_id(book_id) is None:
            raise LibraryError("Book not found")

        if self.members.get_member_by_id(member_id) is None:
            raise LibraryError("Member not found")

        if not self.books.get_by_id(book_id).is_available():
            raise LibraryError("Book not available")

        loan = Loan(loan_id,member_id,book_id,datetime.now())

        book = self.books.get_by_id(book_id)
        book.book_lend_member_id = member_id

        self.books.update(book)

        self.loans.add(loan)
        return loan

    def return_book (self,loan_id:str) -> Loan :

        loan = self.loans.get_by_id(loan_id)

        if loan is None:
            raise LibraryError("loan doesn't Exists")

        if not loan.is_active():
            raise LibraryError("Loan is not active")

        book = self.books.get_by_id(loan.book_id)
        book.book_lend_member_id = None
        self.books.update(book)

        loan.returend_at = datetime.now()
        self.loans.update(loan)
        return loan

    def list_all_loans(self):
        return [loan for loan in self.loans.list_all_loans() if loan.is_active()]







