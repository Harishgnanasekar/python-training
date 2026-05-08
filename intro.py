# Supermarket Management System

items = []

# Function to view items
def view_items():
    if len(items) == 0:
        print("\nNo items available.\n")
    else:
        print("\nAvailable Items")
        print("-" * 50)
        for item in items:
            print(f"Name     : {item['name']}")
            print(f"Quantity : {item['quantity']}")
            print(f"Price    : {item['price']}")
            print("-" * 50)


# Function to add item
def add_item():
    name = input("Enter item name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    item = {
        "name": name,
        "quantity": quantity,
        "price": price
    }

    items.append(item)

    print("\nItem added successfully!\n")


# Function to purchase item
def purchase_item():
    name = input("Enter item name to purchase: ")

    for item in items:
        if item['name'].lower() == name.lower():
            if item['quantity'] > 0:
                qty = int(input("Enter quantity to purchase: "))

                if qty <= item['quantity']:
                    total = qty * item['price']
                    item['quantity'] -= qty

                    print("\nPurchase successful!")
                    print("Total Amount =", total)
                    print("Remaining Quantity =", item['quantity'], "\n")
                else:
                    print("\nInsufficient stock!\n")
            return

    print("\nItem not found!\n")


# Function to search item
def search_item():
    name = input("Enter item name to search: ")

    for item in items:
        if item['name'].lower() == name.lower():
            print("\nItem Found")
            print(item)
            return

    print("\nItem not found!\n")


# Function to edit item
def edit_item():
    name = input("Enter item name to edit: ")

    for item in items:
        if item['name'].lower() == name.lower():
            print("\nCurrent Details")
            print(item)

            new_name = input("Enter new item name: ")
            new_quantity = int(input("Enter new quantity: "))
            new_price = float(input("Enter new price: "))

            item['name'] = new_name
            item['quantity'] = new_quantity
            item['price'] = new_price

            print("\nItem updated successfully!\n")
            return

    print("\nItem not found!\n")


# Main Program
while True:
    print("====== Supermarket Management System ======")
    print("1. View Items")
    print("2. Add Item")
    print("3. Purchase Item")
    print("4. Search Item")
    print("5. Edit Item")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        view_items()

    elif choice == '2':
        add_item()

    elif choice == '3':
        purchase_item()

    elif choice == '4':
        search_item()

    elif choice == '5':
        edit_item()

    elif choice == '6':
        print("\nThank you! Program exited successfully.")
        break

    else:
        print("\nInvalid choice! Please try again.\n")