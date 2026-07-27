# Library Management System (OOP Mini Project)

A console-based Library Management System built in Python, demonstrating core
Object-Oriented Programming principles as required for BCSNT 6063.

## Project Description

This program lets a librarian register books and magazines, register members,
issue and return items, and view the current state of the library. All data
is automatically saved to and loaded from a JSON file, so nothing is lost
between runs.

## OOP Concepts Demonstrated

| Requirement | Where it appears |
|---|---|
| **Abstract Base Class** | `LibraryItem` and `Person` (in `models.py`) are both ABCs using Python's `abc` module. They define abstract methods (`get_details`, `max_borrow_limit`) that subclasses must implement. |
| **Inheritance** | `Book` and `Magazine` inherit from `LibraryItem`. `RegularMember` and `PremiumMember` inherit from `Person`. |
| **Encapsulation (Private Attributes)** | Every class stores its data in double-underscore private attributes (e.g. `__item_id`, `__author`, `__borrowed_items`) and exposes them safely through `@property` methods. |
| **Data Persistence** | `Library.save_data()` and `Library.load_data()` (in `library.py`) read/write all items and members to `data/library_data.json`. |
| **Exception Handling** | Custom `LibraryError` exception plus `try-except` blocks in `library.py` (file I/O, corrupted JSON) and `main.py` (invalid menu input, business-rule violations). |

## Project Structure

```
OOP_Project_Library/
│
├── models.py       # LibraryItem, Book, Magazine, Person, RegularMember, PremiumMember
├── library.py      # Library class: manages items/members, JSON persistence, LibraryError
├── main.py         # Command-line interface (menu loop)
├── data/
│   └── library_data.json   # Auto-created/updated when you save or exit
└── README.md
```

## How to Run

```bash
python main.py
```

You'll see a menu with 9 options:

1. Add Book
2. Add Magazine
3. Add Member
4. Issue Item to Member
5. Return Item
6. View All Items
7. View All Members
8. Save Data
9. Exit

Data is automatically loaded on startup (if a save file exists) and saved
whenever you choose option 8 or exit via option 9.

## Example Session

```
Enter your choice (1-9): 1
Item ID: B001
Title: The Hobbit
Author: J.R.R. Tolkien
ISBN: 978-0345339683
Book 'The Hobbit' added successfully.
```

## Author

[Your Name Here]
