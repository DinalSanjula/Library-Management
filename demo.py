from service import LibraryService
from repositories import InMemoryBookRepository, InMemoryMemberRepository, InMemoryLoanRepository

def run_demo():
    svc = LibraryService(
        books=InMemoryBookRepository(),
        members=InMemoryMemberRepository(),
        loans=InMemoryLoanRepository(),
    )

    svc.add_book('b1', 'The Hobbit', 'J.R.R. Tolkien', '1937')
    svc.register_member('m1', 'Alice')
    svc.borrow_book('l1', 'b1', 'm1')

    print('--- Demo: add book -> add member -> borrow -> list ---')
    print('Added book b1')
    print('Registered member m1')
    print('Borrowed b1 as loan l1 to m1')
    print('\nBooks:')
    for b in svc.list_all_books():
        status = 'Available' if b.is_available() else f"Out by {b.book_lend_member_id}"
        print(f"{b.book_id} | {b.title} | {b.author} | {b.year} | {status}")

    print('\nMembers:')
    for m in svc.list_all_members():
        print(f"{m.member_id} | {m.name}")

    print('\nActive loans:')
    for loan in svc.list_all_loans():
        print(f"{loan.loan_id} | Book: {loan.book_id} | Member: {loan.member_id} | Borrowed at: {loan.borrowed_at}")

if __name__ == '__main__':
    run_demo()
