"""
main.py
-------
Command-line interface for the Library Management System.
Run with:  python main.py
"""

from library import Library, LibraryError


def print_menu():
    print("\n" + "=" * 45)
    print("      LIBRARY MANAGEMENT SYSTEM")
    print("=" * 45)
    print("1. Add Book")
    print("2. Add Magazine")
    print("3. Add Member")
    print("4. Issue Item to Member")
    print("5. Return Item")
    print("6. View All Items")
    print("7. View All Members")
    print("8. Save Data")
    print("9. Exit")
    print("=" * 45)


def main():
    library = Library()
    loaded = library.load_data()
    if loaded:
        print("Existing library data loaded successfully.")
    else:
        print("Starting with a fresh, empty library.")

    while True:
        print_menu()
        choice = input("Enter your choice (1-9): ").strip()

        try:
            if choice == "1":
                item_id = input("Item ID: ").strip()
                title = input("Title: ").strip()
                author = input("Author: ").strip()
                isbn = input("ISBN: ").strip()
                library.add_book(item_id, title, author, isbn)
                print(f"Book '{title}' added successfully.")

            elif choice == "2":
                item_id = input("Item ID: ").strip()
                title = input("Title: ").strip()
                issue_number = input("Issue Number: ").strip()
                publisher = input("Publisher: ").strip()
                library.add_magazine(item_id, title, issue_number, publisher)
                print(f"Magazine '{title}' added successfully.")

            elif choice == "3":
                member_id = input("Member ID: ").strip()
                name = input("Name: ").strip()
                member_type = input("Member type (regular/premium): ").strip()
                library.add_member(member_id, name, member_type)
                print(f"Member '{name}' added successfully.")

            elif choice == "4":
                item_id = input("Item ID to issue: ").strip()
                member_id = input("Member ID: ").strip()
                library.issue_item(item_id, member_id)
                print("Item issued successfully.")

            elif choice == "5":
                item_id = input("Item ID to return: ").strip()
                member_id = input("Member ID: ").strip()
                library.return_item(item_id, member_id)
                print("Item returned successfully.")

            elif choice == "6":
                items = library.list_items()
                if not items:
                    print("No items in the library yet.")
                for item in items:
                    print(item.get_details())

            elif choice == "7":
                members = library.list_members()
                if not members:
                    print("No members registered yet.")
                for member in members:
                    print(member.get_details())

            elif choice == "8":
                if library.save_data():
                    print("Data saved successfully.")

            elif choice == "9":
                library.save_data()
                print("Data saved. Goodbye!")
                break

            else:
                print("Invalid choice. Please enter a number between 1 and 9.")

        except LibraryError as e:
            print(f"Library Error: {e}")
        except ValueError as e:
            print(f"Invalid input: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
