def add_item(items, item):
    items.append(item)
    return items

def remove_item(items, item):
    if item in items:
        items.remove(item)
        print("Item removed successfully.")
    else:
        print("Item not found.")

def search_item(items, item):
    if item in items:
        print("Item found.")
    else:
        print("Item not found.")

def display_items(items):
    if len(items) == 0:
        print("List is empty.")
    else:
        print("\nItems:")
        for i, item in enumerate(items, start=1):
            print(f"{i}. {item}")
