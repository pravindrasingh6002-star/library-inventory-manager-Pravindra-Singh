from library_manager.inventory import LibraryInventory

def menu():
    print("\n===== Library Inventory Manager =====")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. View All Books")
    print("5. Search Book")
    print("6. Exit")

def main():
    inventory = LibraryInventory()

    while True:
        menu()
        choice = input("Enter choice: ")

        try:
            if choice == '1':
                title = input("Enter Title: ")
                author = input("Enter Author: ")
                isbn = input("Enter ISBN: ")
                inventory.add_book(title, author, isbn)
                print("Book added!")

            elif choice == '2':
                isbn = input("Enter ISBN to Issue: ")
                book = inventory.search_by_isbn(isbn)
                if book and book.issue():
                    inventory.save_catalog()
                    print("Book issued!")
                else:
                    print("Book not available!")

            elif choice == '3':
                isbn = input("Enter ISBN to Return: ")
                book = inventory.search_by_isbn(isbn)
                if book and book.return_book():
                    inventory.save_catalog()
                    print("Book returned!")
                else:
                    print("Invalid ISBN!")

            elif choice == '4':
                for b in inventory.display_all():
                    print(b)

            elif choice == '5':
                title = input("Enter title to search: ")
                results = inventory.search_by_title(title)
                for b in results:
                    print(b)

            elif choice == '6':
                print("Goodbye!")
                break

            else:
                print("Invalid choice!")

        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
