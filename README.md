# Inventory App

A simple terminal program for tracking product stock. Built in Python while learning dictionaries, loops, functions, input validation, and file handling.

## Features

- **Add products:** add a new product with a quantity. Adding an existing product increases its stock.
- **Check a product:** look up the quantity of a single product.
- **List all products:** see every product and its quantity.
- **Remove stock:** subtract a quantity from a product. Stock can't go below zero, and products stay in the inventory at 0 when sold out.
- **Input validation:** rejects empty names, non-numbers, and quantities of 0 or less.
- **Saved data:** the inventory is saved to `inventory.json`, so it is still there next time you run the program.

## Requirements

- Python 3
- No extra packages needed (only Python's built-in `json` module)

## How to run

1. Clone the repository:
   ```
   git clone https://github.com/tequilasfather/inventory-app.git
   cd inventory-app
   ```
2. Run the program:
   ```
   python main.py
   ```
3. Choose an option from the menu:
   ```
   1. Add Product
   2. Check Product
   3. List all Products
   4. Remove Product
   5. Quit
   ```

## Notes

- Product names are not case-sensitive (`Apples` and `apples` are the same product).
- `inventory.json` is created the first time you add a product. It is not tracked by Git, so each device keeps its own data.

## What I practised

- Dictionaries and loops
- Breaking a program into functions
- Handling bad input with `try`/`except`
- Saving and loading data with `json`
- Git and GitHub, including branches and merges

## Ideas for next

- Handle a damaged `inventory.json` file
- Add product prices
- Low-stock warnings
