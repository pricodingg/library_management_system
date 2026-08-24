from database import create_connection, fetch_all, execute_query

from datetime import date, timedelta

from mysql.connector import Error


# =========================================================
# GENERAL FUNCTIONS
# =========================================================

def line():
    print("=" * 70)


def pause():
    input("\nPress Enter to continue...")


def get_positive_integer(message):
    while True:
        try:
            value = int(input(message))

            if value > 0:
                return value

            print("Please enter a positive number.")

        except ValueError:
            print("Please enter a valid number.")


# =========================================================
# MEMBER LOGIN
# =========================================================

def member_login():

    line()
    print("MEMBER LOGIN")
    line()

    username = input("Username: ").strip()
    password = input("Password: ").strip()

    query = """
        SELECT member_id, member_name
        FROM members
        WHERE username = %s AND password = %s
    """

    result = fetch_all(query, (username, password))

    if result:
        member = result[0]

        print("\nLogin successful!")
        print("Welcome,", member["member_name"])

        member_menu(member)

    else:
        print("\nInvalid username or password.")


# =========================================================
# LIBRARIAN LOGIN
# =========================================================

def librarian_login():

    line()
    print("LIBRARIAN LOGIN")
    line()

    username = input("Username: ").strip()
    password = input("Password: ").strip()

    query = """
        SELECT librarian_id, librarian_name
        FROM librarians
        WHERE username = %s AND password = %s
    """

    result = fetch_all(query, (username, password))

    if result:
        librarian = result[0]

        print("\nLogin successful!")
        print("Welcome,", librarian["librarian_name"])

        librarian_menu()

    else:
        print("\nInvalid username or password.")


# =========================================================
# MEMBER MENU
# =========================================================

def member_menu(member):

    while True:

        line()
        print("MEMBER MENU")
        line()

        print("1. Search Book")
        print("2. Search by Author")
        print("3. Search by Book and Author")
        print("4. View Available Books")
        print("5. View My Issued Books")
        print("6. View My Overdue Books")
        print("7. Logout")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            search_by_book()

        elif choice == "2":
            search_by_author()

        elif choice == "3":
            search_by_book_and_author()

        elif choice == "4":
            view_available_books()

        elif choice == "5":
            view_my_issued_books(member["member_id"])

        elif choice == "6":
            view_my_overdue_books(member["member_id"])

        elif choice == "7":
            print("\nLogged out successfully.")
            break

        else:
            print("\nInvalid choice.")

        pause()


# =========================================================
# LIBRARIAN MENU
# =========================================================

def librarian_menu():

    while True:

        line()
        print("LIBRARIAN MENU")
        line()

        print("1. Add Author")
        print("2. Add Category")
        print("3. Add Book")
        print("4. View All Books")
        print("5. Search Book")
        print("6. Search by Author")
        print("7. Search by Book and Author")
        print("8. Update Book")
        print("9. Delete Book")
        print("10. Add Member")
        print("11. View Members")
        print("12. Issue Book")
        print("13. Return Book")
        print("14. View Issued Books")
        print("15. View Overdue Books")
        print("16. Library Report")
        print("17. Logout")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_author()

        elif choice == "2":
            add_category()

        elif choice == "3":
            add_book()

        elif choice == "4":
            view_all_books()

        elif choice == "5":
            search_by_book()

        elif choice == "6":
            search_by_author()

        elif choice == "7":
            search_by_book_and_author()

        elif choice == "8":
            update_book()

        elif choice == "9":
            delete_book()

        elif choice == "10":
            add_member()

        elif choice == "11":
            view_members()

        elif choice == "12":
            issue_book()

        elif choice == "13":
            return_book()

        elif choice == "14":
            view_issued_books()

        elif choice == "15":
            view_overdue_books()

        elif choice == "16":
            library_report()

        elif choice == "17":
            print("\nLogged out successfully.")
            break

        else:
            print("\nInvalid choice.")

        pause()


# =========================================================
# ADD AUTHOR
# =========================================================

def add_author():

    line()
    print("ADD AUTHOR")
    line()

    author_name = input("Enter author name: ").strip()

    if not author_name:
        print("Author name cannot be empty.")
        return

    query = """
        INSERT INTO authors (author_name)
        VALUES (%s)
    """

    success = execute_query(query, (author_name,))

    if success:
        print("\nAuthor added successfully.")


# =========================================================
# ADD CATEGORY
# =========================================================

def add_category():

    line()
    print("ADD CATEGORY")
    line()

    category_name = input("Enter category name: ").strip()

    if not category_name:
        print("Category name cannot be empty.")
        return

    query = """
        INSERT INTO categories (category_name)
        VALUES (%s)
    """

    success = execute_query(query, (category_name,))

    if success:
        print("\nCategory added successfully.")


# =========================================================
# ADD BOOK
# =========================================================

def add_book():

    line()
    print("ADD BOOK")
    line()

    title = input("Enter book title: ").strip()
    isbn = input("Enter ISBN: ").strip()

    if not title:
        print("Book title cannot be empty.")
        return

    # Show authors

    authors = fetch_all(
        """
        SELECT author_id, author_name
        FROM authors
        ORDER BY author_name
        """
    )

    if not authors:
        print("\nNo authors found.")
        print("Please add an author first.")
        return

    print("\nAvailable Authors")
    print("-" * 40)

    for author in authors:
        print(
            author["author_id"],
            "-",
            author["author_name"]
        )

    author_id = get_positive_integer(
        "\nEnter author ID: "
    )

    # Check author

    author_check = fetch_all(
        """
        SELECT author_id
        FROM authors
        WHERE author_id = %s
        """,
        (author_id,)
    )

    if not author_check:
        print("Invalid author ID.")
        return

    # Show categories

    categories = fetch_all(
        """
        SELECT category_id, category_name
        FROM categories
        ORDER BY category_name
        """
    )

    if not categories:
        print("\nNo categories found.")
        print("Please add a category first.")
        return

    print("\nAvailable Categories")
    print("-" * 40)

    for category in categories:
        print(
            category["category_id"],
            "-",
            category["category_name"]
        )

    category_id = get_positive_integer(
        "\nEnter category ID: "
    )

    # Check category

    category_check = fetch_all(
        """
        SELECT category_id
        FROM categories
        WHERE category_id = %s
        """,
        (category_id,)
    )

    if not category_check:
        print("Invalid category ID.")
        return

    total_copies = get_positive_integer(
        "Enter total copies: "
    )

    query = """
        INSERT INTO books
        (
            title,
            author_id,
            category_id,
            isbn,
            total_copies,
            available_copies
        )
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    success = execute_query(
        query,
        (
            title,
            author_id,
            category_id,
            isbn,
            total_copies,
            total_copies
        )
    )

    if success:
        print("\nBook added successfully!")
        print("Total copies:", total_copies)
        print("Available copies:", total_copies)


# =========================================================
# VIEW ALL BOOKS
# =========================================================

def view_all_books():

    line()
    print("ALL BOOKS")
    line()

    query = """
        SELECT
            b.book_id,
            b.title,
            a.author_name,
            c.category_name,
            b.isbn,
            b.total_copies,
            b.available_copies
        FROM books b
        JOIN authors a
            ON b.author_id = a.author_id
        JOIN categories c
            ON b.category_id = c.category_id
        ORDER BY b.book_id
    """

    books = fetch_all(query)

    if not books:
        print("No books found.")
        return

    for book in books:

        print("\nBook ID:", book["book_id"])
        print("Title:", book["title"])
        print("Author:", book["author_name"])
        print("Category:", book["category_name"])
        print("ISBN:", book["isbn"])
        print("Total copies:", book["total_copies"])
        print("Available copies:", book["available_copies"])

        if book["available_copies"] > 0:
            print("Status: Available")
        else:
            print("Status: NOT AVAILABLE")

        print("-" * 60)


# =========================================================
# VIEW AVAILABLE BOOKS
# =========================================================

def view_available_books():

    line()
    print("AVAILABLE BOOKS")
    line()

    query = """
        SELECT
            b.book_id,
            b.title,
            a.author_name,
            b.total_copies,
            b.available_copies
        FROM books b
        JOIN authors a
            ON b.author_id = a.author_id
        WHERE b.available_copies > 0
        ORDER BY b.title
    """

    books = fetch_all(query)

    if not books:
        print("No books are currently available.")
        return

    for book in books:

        print(
            f"ID: {book['book_id']} | "
            f"Title: {book['title']} | "
            f"Author: {book['author_name']} | "
            f"Available: {book['available_copies']}/"
            f"{book['total_copies']}"
        )


# =========================================================
# SEARCH BY BOOK
# =========================================================

def search_by_book():

    line()
    print("SEARCH BY BOOK")
    line()

    title = input(
        "Enter book title or keyword: "
    ).strip()

    if not title:
        print("Search value cannot be empty.")
        return

    query = """
        SELECT
            b.book_id,
            b.title,
            a.author_name,
            c.category_name,
            b.total_copies,
            b.available_copies
        FROM books b
        JOIN authors a
            ON b.author_id = a.author_id
        JOIN categories c
            ON b.category_id = c.category_id
        WHERE b.title LIKE %s
        ORDER BY b.title
    """

    books = fetch_all(
        query,
        ("%" + title + "%",)
    )

    display_search_results(books)


# =========================================================
# SEARCH BY AUTHOR
# =========================================================

def search_by_author():

    line()
    print("SEARCH BY AUTHOR")
    line()

    author = input(
        "Enter author name or keyword: "
    ).strip()

    if not author:
        print("Search value cannot be empty.")
        return

    query = """
        SELECT
            b.book_id,
            b.title,
            a.author_name,
            c.category_name,
            b.total_copies,
            b.available_copies
        FROM books b
        JOIN authors a
            ON b.author_id = a.author_id
        JOIN categories c
            ON b.category_id = c.category_id
        WHERE a.author_name LIKE %s
        ORDER BY b.title
    """

    books = fetch_all(
        query,
        ("%" + author + "%",)
    )

    display_search_results(books)


# =========================================================
# SEARCH BY BOOK + AUTHOR
# =========================================================

def search_by_book_and_author():

    line()
    print("SEARCH BY BOOK AND AUTHOR")
    line()

    title = input(
        "Enter book title or keyword: "
    ).strip()

    author = input(
        "Enter author name or keyword: "
    ).strip()

    if not title or not author:
        print("Both fields are required.")
        return

    query = """
        SELECT
            b.book_id,
            b.title,
            a.author_name,
            c.category_name,
            b.total_copies,
            b.available_copies
        FROM books b
        JOIN authors a
            ON b.author_id = a.author_id
        JOIN categories c
            ON b.category_id = c.category_id
        WHERE b.title LIKE %s
        AND a.author_name LIKE %s
        ORDER BY b.title
    """

    books = fetch_all(
        query,
        (
            "%" + title + "%",
            "%" + author + "%"
        )
    )

    display_search_results(books)


# =========================================================
# DISPLAY SEARCH RESULTS
# =========================================================

def display_search_results(books):

    if not books:
        print("\nNo matching books found.")
        return

    print("\nSEARCH RESULTS")
    print("-" * 60)

    for book in books:

        print("Book ID:", book["book_id"])
        print("Title:", book["title"])
        print("Author:", book["author_name"])
        print("Category:", book["category_name"])
        print(
            "Copies:",
            str(book["available_copies"])
            + "/"
            + str(book["total_copies"])
        )

        if book["available_copies"] > 0:
            print("Status: AVAILABLE")
        else:
            print("Status: NOT AVAILABLE")

        print("-" * 60)


# =========================================================
# UPDATE BOOK
# =========================================================

def update_book():

    line()
    print("UPDATE BOOK")
    line()

    book_id = get_positive_integer(
        "Enter book ID: "
    )

    books = fetch_all(
        """
        SELECT *
        FROM books
        WHERE book_id = %s
        """,
        (book_id,)
    )

    if not books:
        print("Book not found.")
        return

    book = books[0]

    print("\nCurrent title:", book["title"])
    print("Current ISBN:", book["isbn"])

    new_title = input(
        "\nNew title "
        "(press Enter to keep current): "
    ).strip()

    new_isbn = input(
        "New ISBN "
        "(press Enter to keep current): "
    ).strip()

    if not new_title:
        new_title = book["title"]

    if not new_isbn:
        new_isbn = book["isbn"]

    new_total = get_positive_integer(
        "New total copies: "
    )

    issued_copies = (
        book["total_copies"]
        - book["available_copies"]
    )

    if new_total < issued_copies:

        print(
            "\nCannot reduce total copies below "
            "currently issued copies."
        )

        return

    new_available = new_total - issued_copies

    query = """
        UPDATE books
        SET title = %s,
            isbn = %s,
            total_copies = %s,
            available_copies = %s
        WHERE book_id = %s
    """

    success = execute_query(
        query,
        (
            new_title,
            new_isbn,
            new_total,
            new_available,
            book_id
        )
    )

    if success:
        print("\nBook updated successfully.")


# =========================================================
# DELETE BOOK
# =========================================================

def delete_book():

    line()
    print("DELETE BOOK")
    line()

    book_id = get_positive_integer(
        "Enter book ID: "
    )

    books = fetch_all(
        """
        SELECT *
        FROM books
        WHERE book_id = %s
        """,
        (book_id,)
    )

    if not books:
        print("Book not found.")
        return

    book = books[0]

    issued_copies = (
        book["total_copies"]
        - book["available_copies"]
    )

    if issued_copies > 0:

        print(
            "\nCannot delete this book because "
            "a copy is currently issued."
        )

        return

    confirm = input(
        f"Delete '{book['title']}'? (y/n): "
    ).lower()

    if confirm != "y":
        print("Deletion cancelled.")
        return

    success = execute_query(
        "DELETE FROM books WHERE book_id = %s",
        (book_id,)
    )

    if success:
        print("\nBook deleted successfully.")


# =========================================================
# ADD MEMBER
# =========================================================

def add_member():

    line()
    print("ADD MEMBER")
    line()

    name = input("Member name: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone: ").strip()
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if not name or not username or not password:

        print(
            "Name, username and password are required."
        )

        return

    query = """
        INSERT INTO members
        (
            member_name,
            email,
            phone,
            username,
            password
        )
        VALUES (%s, %s, %s, %s, %s)
    """

    success = execute_query(
        query,
        (
            name,
            email,
            phone,
            username,
            password
        )
    )

    if success:
        print("\nMember added successfully.")


# =========================================================
# VIEW MEMBERS
# =========================================================

def view_members():

    line()
    print("ALL MEMBERS")
    line()

    query = """
        SELECT
            member_id,
            member_name,
            email,
            phone,
            username
        FROM members
        ORDER BY member_id
    """

    members = fetch_all(query)

    if not members:
        print("No members found.")
        return

    for member in members:

        print(
            f"ID: {member['member_id']} | "
            f"Name: {member['member_name']} | "
            f"Email: {member['email']} | "
            f"Phone: {member['phone']} | "
            f"Username: {member['username']}"
        )


# =========================================================
# ISSUE BOOK
# =========================================================

def issue_book():

    line()
    print("ISSUE BOOK")
    line()

    book_id = get_positive_integer(
        "Enter book ID: "
    )

    member_id = get_positive_integer(
        "Enter member ID: "
    )

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor(dictionary=True)

    try:

        # Get book

        cursor.execute(
            """
            SELECT
                book_id,
                title,
                total_copies,
                available_copies
            FROM books
            WHERE book_id = %s
            FOR UPDATE
            """,
            (book_id,)
        )

        book = cursor.fetchone()

        if not book:

            print("Book not found.")
            connection.rollback()
            return

        # Get member

        cursor.execute(
            """
            SELECT
                member_id,
                member_name
            FROM members
            WHERE member_id = %s
            """,
            (member_id,)
        )

        member = cursor.fetchone()

        if not member:

            print("Member not found.")
            connection.rollback()
            return

        # Check availability

        if book["available_copies"] <= 0:

            print("\nBOOK NOT AVAILABLE")
            print("-" * 40)
            print("Title:", book["title"])
            print(
                "Available copies:",
                book["available_copies"]
            )

            connection.rollback()
            return

        # Check duplicate issue

        cursor.execute(
            """
            SELECT transaction_id
            FROM book_transactions
            WHERE book_id = %s
            AND member_id = %s
            AND status = 'Issued'
            """,
            (book_id, member_id)
        )

        existing = cursor.fetchone()

        if existing:

            print(
                "\nThis member already has "
                "this book."
            )

            connection.rollback()
            return

        issue_date = date.today()

        due_date = issue_date + timedelta(days=7)

        # Create transaction

        cursor.execute(
            """
            INSERT INTO book_transactions
            (
                book_id,
                member_id,
                issue_date,
                due_date,
                status,
                fine_amount
            )
            VALUES (%s, %s, %s, %s, 'Issued', 0)
            """,
            (
                book_id,
                member_id,
                issue_date,
                due_date
            )
        )

        # Decrease available copies

        cursor.execute(
            """
            UPDATE books
            SET available_copies =
                available_copies - 1
            WHERE book_id = %s
            """,
            (book_id,)
        )

        connection.commit()

        print("\nBOOK ISSUED SUCCESSFULLY")
        print("-" * 50)
        print("Book:", book["title"])
        print("Member:", member["member_name"])
        print("Issue date:", issue_date)
        print("Due date:", due_date)
        print(
            "Available copies:",
            book["available_copies"] - 1
        )

    except Error as e:

        connection.rollback()
        print("Issue failed:", e)

    finally:

        cursor.close()
        connection.close()


# =========================================================
# RETURN BOOK
# =========================================================

def return_book():

    line()
    print("RETURN BOOK")
    line()

    transaction_id = get_positive_integer(
        "Enter transaction ID: "
    )

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(
            """
            SELECT
                bt.transaction_id,
                bt.book_id,
                bt.member_id,
                bt.issue_date,
                bt.due_date,
                bt.status,
                b.title,
                m.member_name
            FROM book_transactions bt
            JOIN books b
                ON bt.book_id = b.book_id
            JOIN members m
                ON bt.member_id = m.member_id
            WHERE bt.transaction_id = %s
            FOR UPDATE
            """,
            (transaction_id,)
        )

        transaction = cursor.fetchone()

        if not transaction:

            print("Transaction not found.")
            connection.rollback()
            return

        if transaction["status"] == "Returned":

            print(
                "This book has already been returned."
            )

            connection.rollback()
            return

        return_date = date.today()

        due_date = transaction["due_date"]

        late_days = (
            return_date - due_date
        ).days

        if late_days > 0:
            fine = late_days * 5
        else:
            late_days = 0
            fine = 0

        # Update transaction

        cursor.execute(
            """
            UPDATE book_transactions
            SET return_date = %s,
                status = 'Returned',
                fine_amount = %s
            WHERE transaction_id = %s
            """,
            (
                return_date,
                fine,
                transaction_id
            )
        )

        # Increase available copies

        cursor.execute(
            """
            UPDATE books
            SET available_copies =
                available_copies + 1
            WHERE book_id = %s
            """,
            (transaction["book_id"],)
        )

        connection.commit()

        print("\nBOOK RETURNED SUCCESSFULLY")
        print("-" * 50)
        print("Book:", transaction["title"])
        print(
            "Member:",
            transaction["member_name"]
        )
        print("Issue date:", transaction["issue_date"])
        print("Due date:", transaction["due_date"])
        print("Return date:", return_date)
        print("Late days:", late_days)
        print(f"Fine: ₹{fine}")

    except Error as e:

        connection.rollback()
        print("Return failed:", e)

    finally:

        cursor.close()
        connection.close()


# =========================================================
# VIEW ISSUED BOOKS
# =========================================================

def view_issued_books():

    line()
    print("ISSUED BOOKS")
    line()

    query = """
        SELECT
            bt.transaction_id,
            b.title,
            m.member_name,
            bt.issue_date,
            bt.due_date,
            bt.status
        FROM book_transactions bt
        JOIN books b
            ON bt.book_id = b.book_id
        JOIN members m
            ON bt.member_id = m.member_id
        WHERE bt.status = 'Issued'
        ORDER BY bt.due_date
    """

    transactions = fetch_all(query)

    if not transactions:

        print("No books are currently issued.")
        return

    for transaction in transactions:

        print(
            "Transaction ID:",
            transaction["transaction_id"]
        )

        print("Book:", transaction["title"])
        print("Member:", transaction["member_name"])
        print("Issue date:", transaction["issue_date"])
        print("Due date:", transaction["due_date"])
        print("Status:", transaction["status"])

        print("-" * 60)


# =========================================================
# MY ISSUED BOOKS
# =========================================================

def view_my_issued_books(member_id):

    line()
    print("MY ISSUED BOOKS")
    line()

    query = """
        SELECT
            bt.transaction_id,
            b.title,
            bt.issue_date,
            bt.due_date
        FROM book_transactions bt
        JOIN books b
            ON bt.book_id = b.book_id
        WHERE bt.member_id = %s
        AND bt.status = 'Issued'
        ORDER BY bt.due_date
    """

    transactions = fetch_all(
        query,
        (member_id,)
    )

    if not transactions:

        print("You have no issued books.")
        return

    for transaction in transactions:

        print(
            "Transaction ID:",
            transaction["transaction_id"]
        )

        print("Book:", transaction["title"])
        print("Issue date:", transaction["issue_date"])
        print("Due date:", transaction["due_date"])

        print("-" * 50)


# =========================================================
# OVERDUE BOOKS
# =========================================================

def view_overdue_books():

    line()
    print("OVERDUE BOOKS")
    line()

    query = """
        SELECT
            bt.transaction_id,
            b.title,
            m.member_name,
            bt.due_date,
            DATEDIFF(
                CURDATE(),
                bt.due_date
            ) AS late_days
        FROM book_transactions bt
        JOIN books b
            ON bt.book_id = b.book_id
        JOIN members m
            ON bt.member_id = m.member_id
        WHERE bt.status = 'Issued'
        AND bt.due_date < CURDATE()
        ORDER BY bt.due_date
    """

    transactions = fetch_all(query)

    if not transactions:

        print("No overdue books.")
        return

    for transaction in transactions:

        fine = transaction["late_days"] * 5

        print(
            "Transaction ID:",
            transaction["transaction_id"]
        )

        print("Book:", transaction["title"])
        print("Member:", transaction["member_name"])
        print("Due date:", transaction["due_date"])
        print(
            "Late days:",
            transaction["late_days"]
        )
        print("Current fine: ₹", fine)

        print("-" * 60)


# =========================================================
# MY OVERDUE BOOKS
# =========================================================

def view_my_overdue_books(member_id):

    line()
    print("MY OVERDUE BOOKS")
    line()

    query = """
        SELECT
            bt.transaction_id,
            b.title,
            bt.due_date,
            DATEDIFF(
                CURDATE(),
                bt.due_date
            ) AS late_days
        FROM book_transactions bt
        JOIN books b
            ON bt.book_id = b.book_id
        WHERE bt.member_id = %s
        AND bt.status = 'Issued'
        AND bt.due_date < CURDATE()
    """

    transactions = fetch_all(
        query,
        (member_id,)
    )

    if not transactions:

        print("You have no overdue books.")
        return

    for transaction in transactions:

        fine = transaction["late_days"] * 5

        print("Book:", transaction["title"])
        print("Due date:", transaction["due_date"])
        print(
            "Late days:",
            transaction["late_days"]
        )
        print("Current fine: ₹", fine)

        print("-" * 50)


# =========================================================
# LIBRARY REPORT
# =========================================================

def library_report():

    line()
    print("LIBRARY REPORT")
    line()

    result = fetch_all(
        "SELECT COUNT(*) AS count FROM books"
    )

    total_titles = result[0]["count"]

    result = fetch_all(
        """
        SELECT COALESCE(
            SUM(total_copies), 0
        ) AS count
        FROM books
        """
    )

    total_copies = result[0]["count"]

    result = fetch_all(
        """
        SELECT COALESCE(
            SUM(available_copies), 0
        ) AS count
        FROM books
        """
    )

    available_copies = result[0]["count"]

    issued_copies = (
        total_copies - available_copies
    )

    result = fetch_all(
        "SELECT COUNT(*) AS count FROM members"
    )

    total_members = result[0]["count"]

    result = fetch_all(
        """
        SELECT COUNT(*) AS count
        FROM book_transactions
        WHERE status = 'Issued'
        """
    )

    active_issues = result[0]["count"]

    result = fetch_all(
        """
        SELECT COUNT(*) AS count
        FROM book_transactions
        WHERE status = 'Issued'
        AND due_date < CURDATE()
        """
    )

    overdue_books = result[0]["count"]

    result = fetch_all(
        """
        SELECT COALESCE(
            SUM(fine_amount), 0
        ) AS total
        FROM book_transactions
        WHERE status = 'Returned'
        """
    )

    total_fines = result[0]["total"]

    print("Total book titles:", total_titles)
    print("Total physical copies:", total_copies)
    print("Available copies:", available_copies)
    print("Currently issued:", issued_copies)
    print("Total members:", total_members)
    print("Active issues:", active_issues)
    print("Overdue books:", overdue_books)
    print("Collected fines: ₹", total_fines)


# =========================================================
# MAIN MENU
# =========================================================

def main():

    while True:

        line()
        print("LIBRARY MANAGEMENT SYSTEM")
        line()

        print("1. Member Login")
        print("2. Librarian Login")
        print("3. Exit")

        choice = input(
            "\nEnter your choice: "
        )

        if choice == "1":

            member_login()

        elif choice == "2":

            librarian_login()

        elif choice == "3":

            print(
                "\nThank you for using "
                "Library Management System."
            )

            break

        else:

            print("\nInvalid choice.")


# =========================================================
# START PROGRAM
# =========================================================

if __name__ == "__main__":
    main()
