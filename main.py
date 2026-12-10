import json
import os


def save_inventory():
    with open("inventory.json", "w") as file:
        json.dump(inventory, file)


def load_inventory():
    try:
        with open("inventory.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        os.replace("inventory.json", "inventory.json.bak")
        print(
            "Saved file was damaged. Backed it up as inventory.json.bak and started fresh."
        )
        return {}


# create a function for list all products.
def list_products():
    # user can see a list of the products added plus the quantity of each product.
    if not inventory:
        print("Inventory is empty. ")
    else:
        for name, info in inventory.items():
            price = info["price"]
            qty = info["quantity"]
            print(f"{name} | {qty} | R{price:.2f}")




def add_products():
    product = input("Enter Product: ").lower().strip()
    # ask the user for the quantity of the product and check if it is a valid number
    if product == "":
        print("You can not leave it empty. ")
        return

    try:
        quantity = int(input("Enter Quantity: "))
    except ValueError:
        print("Enter a number")
        return 
    if quantity <= 0:
                print("Enter a valid amount (more than 0). ")
                return
    
    if product in inventory:
        inventory[product]["quantity"] += quantity
    else:
        try:
            price = float(input("Enter Price: "))
        except ValueError:
            print("Enter a number. ")
            return
        if price < 0:
            print("Enter a valid amount. ")
            return
        inventory[product] = {"quantity": quantity, "price": price }

    save_inventory()


def check_products():
    product_choice = input("Enter Product: ").lower().strip()
    # user selects a product of choice to check specifically for that product.
    if product_choice in inventory:
        print(f"Product: {product_choice} | Qty: {inventory[product_choice]["quantity"]} | Price: R{inventory[product_choice]["price"]} ")
    else:
        print("Product does not exist")


def remove_products():
    product = input("Enter Product: ").lower().strip()
    if product in inventory:
        # ask the user for the quantity of the product to remove and check if it is a valid number
        try:
            remove_quantity = int(input("Enter quantity to remove: "))
        except ValueError:
            print("Enter a number.")
            return
        # check if the quantity to remove is less than or equal to 0 or greater than the available quantity
        if remove_quantity <= 0:
            print("Number can not be less than 1. ")
            return
        # check if the quantity to remove is greater than the available quantity.
        elif remove_quantity > inventory[product]["quantity"]:
            print(f"Only {inventory[product]} available. ")
            return
        # if the quantity to remove is valid, subtract it from the available quantity and display the new quantity.
        inventory[product]["quantity"] -= remove_quantity
        save_inventory()
        # check if the product is now out of stock and display a message accordingly.
        if inventory[product]["quantity"] == 0:
            print(f"{product} is now out of stock (0)")
        else:
            print(f"{product} now has {inventory[product]["quantity"]} left")
    else:
        print("Product does not exist. ")


inventory = load_inventory()

# start a loop that repeats forever
while True:
    # print the menu for the user to select an option
    print(
        "1. Add Product\n2. Check Product\n3. List all Products\n4. Remove Product\n5. Quit"
    )
    # ask the user for their choice
    choice = input("Select: ")
    if choice == "1":
        add_products()

    # ask the user the name of the prodct and display it to them with the quantity.
    elif choice == "2":
        check_products()

    elif choice == "3":
        list_products()

    # user can remove a product from the inventory by entering the name of the product and the quantity to remove.
    elif choice == "4":
        remove_products()

    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid option.")
