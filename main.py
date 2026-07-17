from utils import add_item, remove_item, search_item, display_items

items = []

while True:
    print("\n===== Item Manager =====")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. Search Item")
    print("4. Display Items")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item to add: ")
        add_item(items, item)
        print("Item added successfully.")

    elif choice == "2":
        item = input("Enter item to remove: ")
        remove_item(items, item)

    elif choice == "3":
        item = input("Enter item to search: ")
        search_item(items, item)

    elif choice == "4":
        display_items(items)

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please try again.")
