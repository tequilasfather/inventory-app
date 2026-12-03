#create an empty dictionary called inventory
inventory = {} 

# start a loop that repeats forever
while True:
    # print the menu
    print('1. Add Product\n2. Check Product\n3. List all Products\n4. Quit')

    # ask the user for their choice
    choice = input('Select: ')
    if choice == '1':
        product = input('Enter Product: ').lower().strip()
        try:
            quantity = int(input('Enter Quantity: ')) 
        except ValueError:
            print('Please enter a whole number. ')
            continue
        if quantity <= 0:
            print('Enter a valid amount (more than 0). ')
        elif product == '':
            print('You can not leave it empty. ')
            continue 
        inventory[product] = inventory.get(product, 0) + quantity

    # ask the user the name of the prodct and display it to them with the quantity. 
    elif choice == '2':
        product_choice = input('Enter Product: ').lower().strip()
        if product_choice in inventory:
            print(f'Product: {product_choice} | Quantity: {inventory[product_choice]}')
        else:
            print('Product does not exist')

    elif choice == '3':
        if not inventory: 
            print('Inventory is empty. ')
        else:
            for name, qty in inventory.items():
                print({f'{name} | {quantity}'})

    #if the choice is 3 stop the loop
    elif choice == '4':
        break 

    else:
        print('Invalid option.')

