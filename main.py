#create an empty dictionary called inventory
inventory = {} 
#create a function for list all products.
def list_products():
    #user can see a list of the products added plus the quantity of each product. 
    if not inventory: 
        print('Inventory is empty. ')
    else:
        for name, qty in inventory.items():
            print(f'{name} | {qty}')


# start a loop that repeats forever
while True:
    # print the menu for the user to select an option
    print('1. Add Product\n2. Check Product\n3. List all Products\n4. Remove Product\n5. Quit')
    # ask the user for their choice
    choice = input('Select: ')
    if choice == '1':
        product = input('Enter Product: ').lower().strip()
        if product in inventory:
            print(f'{product} already exists. {product} | {inventory[product]} ')
            continue
        #ask the user for the quantity of the product and check if it is a valid number
        try:
            quantity = int(input('Enter Quantity: ')) 
        except ValueError:
            print('Enter a number. ')
            continue
        if quantity <= 0:
            print('Enter a valid amount (more than 0). ')
            continue
        elif product == '':
            print('You can not leave it empty. ')
            continue 
        inventory[product] = inventory.get(product, 0) + quantity
    # ask the user the name of the prodct and display it to them with the quantity. 
    elif choice == '2':
        product_choice = input('Enter Product: ').lower().strip()
        #user selects a product of choice to check specifically for that product. 
        if product_choice in inventory:
            print(f'Product: {product_choice} | Quantity: {inventory[product_choice]}')
        else:
            print('Product does not exist')
    elif choice == '3':
        list_products()
    #user can remove a product from the inventory by entering the name of the product and the quantity to remove.
    elif choice == '4':
        remove_product = input('Enter Product: ').lower().strip()
        if remove_product in inventory:
            #ask the user for the quantity of the product to remove and check if it is a valid number
            try:
                remove_quantity = int(input('Enter quantity to remove: '))
            except ValueError:
                print('Enter a number.')
                continue
            #check if the quantity to remove is less than or equal to 0 or greater than the available quantity
            if remove_quantity <= 0:
                    print('Number can not be less than 1. ')
                    continue
            #check if the quantity to remove is greater than the available quantity.     
            elif remove_quantity > inventory[remove_product]:
                print(f'Only {inventory[remove_product]} available. ')
                continue
            #if the quantity to remove is valid, subtract it from the available quantity and display the new quantity.
            inventory[remove_product] -= remove_quantity
            #check if the product is now out of stock and display a message accordingly.
            if inventory[remove_product] == 0:
                print(f'{remove_product} is now out of stock (0)')
            else:
                print(f'{remove_product} now has {inventory[remove_product]} left') 
        else:
            print('Product does not exist. ')
    elif choice == '5':
        print('Goodbye!')
        break 
    else:
        print('Invalid option.')

