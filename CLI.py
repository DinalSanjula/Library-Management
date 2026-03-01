from service import LibraryService, LibraryError
from repositories import InMemoryLoanRepository,InMemoryBookRespository,InMemoryMemberRepository

library_service = LibraryService(books=InMemoryBookRespository(),
                                 members=InMemoryMemberRepository(),
                                 loans=InMemoryLoanRepository())
def list_books():
    books = LibraryService.list_all_books()

    for book in books:
        staus = "Available" if book.is_available() else f"Out by - {book.book_lend_member_id}"

        print(f"Book id - {book.book_id} Title - {book.title} Authr - {book.author} year -{book.year} status - {staus}")

def add_book():
    book_id = input("Enter book id : ")
    title = input("Enter title : ")
    author = input("Enter book author : ")
    year = input("Enter published year : ")

    try:
        LibraryService.add_book(book_id,title,author,year)

    except LibraryError as e:

        print(e)

def add_member():

    member_id = input("Enter Member ID : ")
    member_name = input("Enter Member Name")


    try:
        library_service.register_member(member_name,member_name)

    except LibraryError as e:

        print(e)



while 1:

    print("""Library Management System 
    ---------------""")
    choice = input("""
    press 1 to List 
    press 2 to add books
    press 3 to add member
    press 4 to borrow book
    press 5 to return book """)

    if choice == "1" :

        list_books()

    if choice == "2":

        add_book()

    if choice == "3":

        add_member()






