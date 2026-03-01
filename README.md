# Library Management System

This repository contains a simple backend for a library management system along with a command-line interface and unit tests.

## Project Structure

- `models.py` – dataclasses representing `Book`, `Member`, and `Loan`.
- `repositories.py` – abstract repository interfaces and in-memory implementations.
- `service.py` – business logic (add book, register member, borrow/return books, etc.).
- `app.py` – interactive command‑line application using the service layer.
- `CLI.py` / `CLI (P).py` – earlier CLI scripts (the latter is a polished prototype).
- `tests/test_service.py` – pytest-compatible unit tests for the service layer.

## Usage

### Run the application

1. Open a terminal in the workspace root (`e:\Library Management`).
2. Ensure you have Python 3.10+ installed.
3. (Optional) create a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
4. Launch the CLI:
   ```powershell
   python app.py
   ```

Follow the on‑screen menu to add books and members, borrow/return items, and list records.

### Run tests

Install `pytest` if not already present:

```powershell
pip install pytest
```

Then run

```powershell
pytest -q
```

All tests are defined in `tests/test_service.py` and verify the core business logic.

## Extending the System

- Replace in-memory repositories with file/SQL-backed implementations by subclassing the abstract repository interfaces.
- Add a web UI or REST API on top of `LibraryService`.
- Enhance models with additional fields (e.g. ISBN, address).

---

> ⭐ This backend is fully operational; start by running `python app.py` and follow the menu.

## Demo (example run)

Below is a short non-interactive demo that was run against the service layer. It shows adding a book, registering a member, borrowing the book, and listing current state.

Output from the demo:

```text
--- Demo: add book -> add member -> borrow -> list ---
Added book b1
Registered member m1
Borrowed b1 as loan l1 to m1

Books:
b1 | The Hobbit | J.R.R. Tolkien | 1937 | Out by m1

Members:
m1 | Alice

Active loans:
l1 | Book: b1 | Member: m1 | Borrowed at: 2026-03-01 13:04:32.482312
```

To reproduce locally, create a short script file `demo.py` with the following contents and run it with `python demo.py`:

```python
from service import LibraryService
from repositories import InMemoryBookRepository, InMemoryMemberRepository, InMemoryLoanRepository

svc = LibraryService(
   books=InMemoryBookRepository(),
   members=InMemoryMemberRepository(),
   loans=InMemoryLoanRepository(),
)

svc.add_book('b1', 'The Hobbit', 'J.R.R. Tolkien', '1937')
svc.register_member('m1', 'Alice')
svc.borrow_book('l1', 'b1', 'm1')

for b in svc.list_all_books():
   status = 'Available' if b.is_available() else f"Out by {b.book_lend_member_id}"
   print(f"{b.book_id} | {b.title} | {b.author} | {b.year} | {status}")

for m in svc.list_all_members():
   print(f"{m.member_id} | {m.name}")

for loan in svc.list_all_loans():
   print(f"{loan.loan_id} | Book: {loan.book_id} | Member: {loan.member_id} | Borrowed at: {loan.borrowed_at}")
```

Reproduction commands:

```powershell
# optional venv
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install flask pytest

# run the demo script
python demo.py
```