# Shopping Mall Management System
# Console-based Python Program

shops = {}
products = {}
sales = []

# -------------------------------
# SHOP MANAGEMENT
# -------------------------------
def add_shop():
    shop_id = input("Enter Shop ID: ")
    if shop_id in shops:
        print("Shop already exists.")
        return
    name = input("Enter Shop Name: ")
    owner = input("Enter Owner Name: ")
    shops[shop_id] = {
        "name": name,
        "owner": owner
    }
    print("Shop added successfully.")

def view_shops():
    if not shops:
        print("No shops available.")
        return
    print("\n--- Shop List ---")
    for sid, details in shops.items():
        print(f"ID: {sid}, Name: {details['name']}, Owner: {details['owner']}")

# -------------------------------
# PRODUCT MANAGEMENT
# -------------------------------
def add_product():
    product_id = input("Enter Product ID: ")
    if product_id in products:
        print("Product already exists.")
        return
    name = input("Enter Product Name: ")
    price = float(input("Enter Price: "))
    quantity = int(input("Enter Quantity: "))
    shop_id = input("Enter Shop ID: ")

    if shop_id not in shops:
        print("Shop does not exist.")
        return

    products[product_id] = {
        "name": name,
        "price": price,
        "quantity": quantity,
        "shop_id": shop_id
    }
    print("Product added successfully.")

def view_products():
    if not products:
        print("No products available.")
        return
    print("\n--- Product List ---")
    for pid, details in products.items():
        print(
            f"ID: {pid}, Name: {details['name']}, "
            f"Price: {details['price']}, "
            f"Qty: {details['quantity']}, "
            f"Shop: {details['shop_id']}"
        )

# -------------------------------
# SALES MANAGEMENT
# -------------------------------
def make_sale():
    product_id = input("Enter Product ID: ")
    if product_id not in products:
        print("Product not found.")
        return

    quantity = int(input("Enter Quantity to Sell: "))
    product = products[product_id]

    if quantity > product["quantity"]:
        print("Insufficient stock.")
        return

    total_price = quantity * product["price"]
    product["quantity"] -= quantity

    sales.append({
        "product_id": product_id,
        "quantity": quantity,
        "total": total_price
    })

    print(f"Sale successful. Total Amount: {total_price}")

def view_sales():
    if not sales:
        print("No sales recorded.")
        return
    print("\n--- Sales Report ---")
    for i, sale in enumerate(sales, start=1):
        print(
            f"{i}. Product ID: {sale['product_id']}, "
            f"Quantity: {sale['quantity']}, "
            f"Total: {sale['total']}"
        )

# -------------------------------
# MAIN MENU
# -------------------------------
def main_menu():
    while True:
        print("\n==== Shopping Mall Management System ====")
        print("1. Add Shop")
        print("2. View Shops")
        print("3. Add Product")
        print("4. View Products")
        print("5. Make Sale")
        print("6. View Sales Report")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_shop()
        elif choice == "2":
            view_shops()
        elif choice == "3":
            add_product()
        elif choice == "4":
            view_products()
        elif choice == "5":
            make_sale()
        elif choice == "6":
            view_sales()
        elif choice == "7":
            print("Exiting system. Thank you.")
            break
        else:
            print("Invalid choice. Try again.")

# -------------------------------
# PROGRAM START
# -------------------------------
main_menu()
