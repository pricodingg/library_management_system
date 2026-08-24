# 📚 Library Management System

A menu-driven Python application connected to a MySQL database for managing books, members, librarians, issues, returns, and fines.

---

## 📖 Project Overview

The **Library Management System** is a console-based Python application that connects to a MySQL database to manage the day-to-day operations of a library.

It handles books, authors, categories, library members, librarians, book issues and returns, due dates, and overdue fines — demonstrating practical integration between Python and MySQL.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic |
| MySQL | Data storage |
| MySQL Workbench | Database design & management |
| mysql-connector-python | Python–MySQL connectivity |
| VS Code | Development environment |

---

## 🎯 Project Objective

The main objective of this project is to build a simple, computerized library management system that can:

- Store and manage book information
- Store author and category information
- Manage library members
- Provide separate member and librarian access
- Search books by title, author, or both
- Display available copies
- Issue and return books
- Automatically update available copies
- Calculate overdue fines
- Display overdue books
- Generate library reports

---

## 👥 User Roles

The system supports two types of users, each with a dedicated login and menu.

### 🧑‍🎓 Member

Members can:

- Log in
- Search books by title
- Search books by author
- Search by book title and author
- View available books
- View their issued books
- View their overdue books
- View their current estimated fine

> Members **cannot** modify any library records.

### 🧑‍💼 Librarian

Librarians can:

- Log in
- Add books
- View all books
- Search books, by author, or by both
- Update books
- Delete books
- Add members
- View members
- Issue books
- Return books
- View issued books
- View overdue books
- Generate library reports

---

## 🗄️ Database

The project uses **MySQL** as its database.

**Database name:** `library_management`

---

## 📂 Project Structure

```
library-management-system/
│
├── database.py     # Handles MySQL connection and query execution
├── main.py          # Application menus and business logic
└── README.md        # Project documentation
```

---

## 🚀 Getting Started

1. Install the required package:
   ```
   pip install mysql-connector-python
   ```
2. Create the `library_management` database in MySQL.
3. Update the database credentials in `database.py`.
4. Run the application:
   ```
   python main.py
   ```

---


Built as a demonstration of Python and MySQL integration for library operations management.