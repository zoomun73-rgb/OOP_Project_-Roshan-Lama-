"""
library.py
----------
The Library class: manages items and members, and handles saving/loading
data to/from a JSON file. Demonstrates exception handling for file errors
and invalid operations.
"""

import json
import os
from models import Book, Magazine, RegularMember, PremiumMember


class LibraryError(Exception):
    """Custom exception for library-specific errors."""
    pass


class Library:
    def __init__(self, data_file="data/library_data.json"):
        self.__data_file = data_file
        self.__items = {}      # item_id -> LibraryItem
        self.__members = {}    # member_id -> Person

    # ------------------------------------------------------------------
    # ITEM MANAGEMENT
    # ------------------------------------------------------------------
    def add_book(self, item_id, title, author, isbn):
        if item_id in self.__items:
            raise LibraryError(f"Item ID '{item_id}' already exists.")
        self.__items[item_id] = Book(item_id, title, author, isbn)

    def add_magazine(self, item_id, title, issue_number, publisher):
        if item_id in self.__items:
            raise LibraryError(f"Item ID '{item_id}' already exists.")
        self.__items[item_id] = Magazine(item_id, title, issue_number, publisher)

    def list_items(self):
        return list(self.__items.values())

    # ------------------------------------------------------------------
    # MEMBER MANAGEMENT
    # ------------------------------------------------------------------
    def add_member(self, member_id, name, member_type="regular"):
        if member_id in self.__members:
            raise LibraryError(f"Member ID '{member_id}' already exists.")
        if member_type.lower() == "premium":
            self.__members[member_id] = PremiumMember(member_id, name)
        else:
            self.__members[member_id] = RegularMember(member_id, name)

    def list_members(self):
        return list(self.__members.values())

    # ------------------------------------------------------------------
    # ISSUE / RETURN LOGIC
    # ------------------------------------------------------------------
    def issue_item(self, item_id, member_id):
        if item_id not in self.__items:
            raise LibraryError(f"No item found with ID '{item_id}'.")
        if member_id not in self.__members:
            raise LibraryError(f"No member found with ID '{member_id}'.")

        item = self.__items[item_id]
        member = self.__members[member_id]

        if item.is_issued:
            raise LibraryError(f"'{item.title}' is already issued.")
        if len(member.borrowed_items) >= member.max_borrow_limit():
            raise LibraryError(f"{member.name} has reached their borrow limit.")

        item.mark_issued()
        member.add_borrowed_item(item_id)

    def return_item(self, item_id, member_id):
        if item_id not in self.__items:
            raise LibraryError(f"No item found with ID '{item_id}'.")
        if member_id not in self.__members:
            raise LibraryError(f"No member found with ID '{member_id}'.")

        item = self.__items[item_id]
        member = self.__members[member_id]

        if item_id not in member.borrowed_items:
            raise LibraryError(f"{member.name} did not borrow '{item.title}'.")

        item.mark_returned()
        member.remove_borrowed_item(item_id)

    # ------------------------------------------------------------------
    # PERSISTENCE (JSON) WITH EXCEPTION HANDLING
    # ------------------------------------------------------------------
    def save_data(self):
        try:
            os.makedirs(os.path.dirname(self.__data_file), exist_ok=True)
            data = {
                "items": [item.to_dict() for item in self.__items.values()],
                "members": [member.to_dict() for member in self.__members.values()],
            }
            with open(self.__data_file, "w") as f:
                json.dump(data, f, indent=4)
            return True
        except (IOError, OSError) as e:
            print(f"Error saving data: {e}")
            return False

    def load_data(self):
        if not os.path.exists(self.__data_file):
            # Nothing to load yet — not an error on first run.
            return False

        try:
            with open(self.__data_file, "r") as f:
                data = json.load(f)

            self.__items = {}
            for entry in data.get("items", []):
                if entry["type"] == "Book":
                    item = Book(entry["item_id"], entry["title"], entry["author"], entry["isbn"])
                else:
                    item = Magazine(entry["item_id"], entry["title"],
                                     entry["issue_number"], entry["publisher"])
                if entry.get("is_issued"):
                    item.mark_issued()
                self.__items[entry["item_id"]] = item

            self.__members = {}
            for entry in data.get("members", []):
                if entry["type"] == "PremiumMember":
                    member = PremiumMember(entry["member_id"], entry["name"])
                else:
                    member = RegularMember(entry["member_id"], entry["name"])
                for item_id in entry.get("borrowed_items", []):
                    member.add_borrowed_item(item_id)
                self.__members[entry["member_id"]] = member

            return True
        except (IOError, OSError) as e:
            print(f"Error reading data file: {e}")
            return False
        except (json.JSONDecodeError, KeyError) as e:
            print(f"Data file is corrupted or invalid: {e}")
            return False
