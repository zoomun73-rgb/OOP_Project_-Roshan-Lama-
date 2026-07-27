"""
models.py
---------
Core classes for the Library Management System.

Demonstrates:
- Abstract Base Class (LibraryItem, Person)
- Inheritance (Book/Magazine from LibraryItem, RegularMember/PremiumMember from Person)
- Encapsulation (private attributes with name-mangling, accessed via properties)
"""

from abc import ABC, abstractmethod


# ---------------------------------------------------------------------------
# ABSTRACT BASE CLASS #1: LibraryItem
# ---------------------------------------------------------------------------
class LibraryItem(ABC):
    """Abstract base class for anything that can be stored/issued in the library."""

    def __init__(self, item_id, title):
        self.__item_id = item_id          # private attribute (encapsulation)
        self.__title = title              # private attribute
        self.__is_issued = False          # private attribute

    # ---- properties (controlled access to private attributes) ----
    @property
    def item_id(self):
        return self.__item_id

    @property
    def title(self):
        return self.__title

    @property
    def is_issued(self):
        return self.__is_issued

    def mark_issued(self):
        self.__is_issued = True

    def mark_returned(self):
        self.__is_issued = False

    @abstractmethod
    def get_details(self):
        """Every subclass MUST implement its own way of describing itself."""
        pass

    @abstractmethod
    def to_dict(self):
        """Every subclass MUST implement its own JSON-serializable representation."""
        pass


# ---------------------------------------------------------------------------
# INHERITANCE: Book and Magazine both inherit from LibraryItem
# ---------------------------------------------------------------------------
class Book(LibraryItem):
    def __init__(self, item_id, title, author, isbn):
        super().__init__(item_id, title)
        self.__author = author            # private attribute specific to Book
        self.__isbn = isbn                 # private attribute specific to Book

    @property
    def author(self):
        return self.__author

    @property
    def isbn(self):
        return self.__isbn

    def get_details(self):
        status = "Issued" if self.is_issued else "Available"
        return (f"[BOOK] ID:{self.item_id} | '{self.title}' by {self.__author} "
                f"| ISBN:{self.__isbn} | Status: {status}")

    def to_dict(self):
        return {
            "type": "Book",
            "item_id": self.item_id,
            "title": self.title,
            "author": self.__author,
            "isbn": self.__isbn,
            "is_issued": self.is_issued,
        }


class Magazine(LibraryItem):
    def __init__(self, item_id, title, issue_number, publisher):
        super().__init__(item_id, title)
        self.__issue_number = issue_number
        self.__publisher = publisher

    @property
    def issue_number(self):
        return self.__issue_number

    @property
    def publisher(self):
        return self.__publisher

    def get_details(self):
        status = "Issued" if self.is_issued else "Available"
        return (f"[MAGAZINE] ID:{self.item_id} | '{self.title}' "
                f"(Issue #{self.__issue_number}, {self.__publisher}) | Status: {status}")

    def to_dict(self):
        return {
            "type": "Magazine",
            "item_id": self.item_id,
            "title": self.title,
            "issue_number": self.__issue_number,
            "publisher": self.__publisher,
            "is_issued": self.is_issued,
        }


# ---------------------------------------------------------------------------
# ABSTRACT BASE CLASS #2: Person
# ---------------------------------------------------------------------------
class Person(ABC):
    """Abstract base class for any person registered with the library."""

    def __init__(self, member_id, name):
        self.__member_id = member_id
        self.__name = name
        self.__borrowed_items = []   # list of item_ids currently borrowed

    @property
    def member_id(self):
        return self.__member_id

    @property
    def name(self):
        return self.__name

    @property
    def borrowed_items(self):
        return list(self.__borrowed_items)   # return a copy (protect internal state)

    def add_borrowed_item(self, item_id):
        self.__borrowed_items.append(item_id)

    def remove_borrowed_item(self, item_id):
        if item_id in self.__borrowed_items:
            self.__borrowed_items.remove(item_id)

    @abstractmethod
    def max_borrow_limit(self):
        """Each member type defines its own borrowing limit."""
        pass

    def get_details(self):
        return (f"ID:{self.member_id} | {self.name} | Type: {self.__class__.__name__} "
                f"| Borrowed: {len(self.__borrowed_items)}/{self.max_borrow_limit()}")

    def to_dict(self):
        return {
            "type": self.__class__.__name__,
            "member_id": self.member_id,
            "name": self.name,
            "borrowed_items": self.borrowed_items,
        }


# ---------------------------------------------------------------------------
# INHERITANCE: RegularMember and PremiumMember both inherit from Person
# ---------------------------------------------------------------------------
class RegularMember(Person):
    def max_borrow_limit(self):
        return 3


class PremiumMember(Person):
    def max_borrow_limit(self):
        return 10
