import sqlite3

# Connect to database (creates library.db automatically)
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# ------------------ CREATE TABLES ------------------

# Books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    available INTEGER DEFAULT 1
)
""")

# Users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
""")

# Issued books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS issued_books (
    issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id INTEGER,
    user_id INTEGER,
    FOREIGN KEY(book_id) REFERENCES books(book_id),
    FOREIGN KEY(user_id) REFERENCES users(user_id)
)
""")

conn.commit()

# ------------------ FUNCTIONS ------------------

def add_book(title, author):
    cursor.execute("INSERT INTO books (title, author) VALUES (?, ?)", (title, author))
    conn.commit()
    print("Book added successfully.")

def add_user(name):
    cursor.execute("INSERT INTO users (name) VALUES (?)", (name,))
    conn.commit()
    print("User added successfully.")

def issue_book(book_id, user_id):
    cursor.execute("SELECT available FROM books WHERE book_id = ?", (book_id,))
    book = cursor.fetchone()

    if book and book[0] == 1:
        cursor.execute("INSERT INTO issued_books (book_id, user_id) VALUES (?, ?)", (book_id, user_id))
        cursor.execute("UPDATE books SET available = 0 WHERE book_id = ?", (book_id,))
        conn.commit()
        print("Book issued successfully.")
    else:
        print("Book not available.")

def return_book(book_id):
    cursor.execute("DELETE FROM issued_books WHERE book_id = ?", (book_id,))
    cursor.execute("UPDATE books SET available = 1 WHERE book_id = ?", (book_id,))
    conn.commit()
    print("Book returned successfully.")

def view_issued_books():
    cursor.execute("""
    SELECT users.name, books.title
    FROM issued_books
    JOIN users ON issued_books.user_id = users.user_id
    JOIN books ON issued_books.book_id = books.book_id
    """)

    rows = cursor.fetchall()

    if rows:
        for row in rows:
            print(f"User: {row[0]} → Book: {row[1]}")
    else:
        print("No books currently issued.")

# ------------------ MAIN MENU ------------------

if __name__ == "__main__":
    while True:
        print("\n1. Add Book")
        print("2. Add User")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. View Issued Books")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Enter title: ")
            author = input("Enter author: ")
            add_book(title, author)

        elif choice == "2":
            name = input("Enter user name: ")
            add_user(name)

        elif choice == "3":
            book_id = int(input("Enter book ID: "))
            user_id = int(input("Enter user ID: "))
            issue_book(book_id, user_id)

        elif choice == "4":
            book_id = int(input("Enter book ID: "))
            return_book(book_id)

        elif choice == "5":
            view_issued_books()

        elif choice == "6":
            print("Exiting system.")
            break

        else:
            print("Invalid choice.")

    conn.close()