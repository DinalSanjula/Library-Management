from flask import Flask, render_template, request, redirect, url_for
from service import LibraryService, LibraryError
from repositories import InMemoryBookRepository, InMemoryMemberRepository, InMemoryLoanRepository

app = Flask(__name__)

# initialize same service used by CLI
library_service = LibraryService(
    books=InMemoryBookRepository(),
    members=InMemoryMemberRepository(),
    loans=InMemoryLoanRepository(),
)


def handle_error(e):
    return str(e), 400


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/books")
def list_books():
    books = library_service.list_all_books()
    return render_template("books.html", books=books)


@app.route("/books/add", methods=["GET", "POST"])
def add_book():
    message = None
    if request.method == "POST":
        try:
            library_service.add_book(
                request.form["book_id"],
                request.form["title"],
                request.form["author"],
                request.form["year"],
            )
            message = "Book added successfully."
        except LibraryError as e:
            message = str(e)
    return render_template("add_book.html", message=message)


@app.route("/members")
def list_members():
    members = library_service.list_all_members()
    return render_template("members.html", members=members)


@app.route("/members/add", methods=["GET", "POST"])
def add_member():
    message = None
    if request.method == "POST":
        try:
            library_service.register_member(
                request.form["member_id"], request.form["name"]
            )
            message = "Member registered successfully."
        except LibraryError as e:
            message = str(e)
    return render_template("add_member.html", message=message)


@app.route("/borrow", methods=["GET", "POST"])
def borrow():
    message = None
    if request.method == "POST":
        try:
            library_service.borrow_book(
                request.form["loan_id"],
                request.form["book_id"],
                request.form["member_id"],
            )
            message = "Book borrowed successfully."
        except LibraryError as e:
            message = str(e)
    return render_template("borrow.html", message=message)


@app.route("/return", methods=["GET", "POST"])
def return_book():
    message = None
    if request.method == "POST":
        try:
            library_service.return_book(request.form["loan_id"])
            message = "Book returned successfully."
        except LibraryError as e:
            message = str(e)
    return render_template("return.html", message=message)


@app.route("/loans")
def list_loans():
    loans = library_service.list_all_loans(active_only=True)
    return render_template("loans.html", loans=loans)


if __name__ == "__main__":
    app.run(debug=True)
