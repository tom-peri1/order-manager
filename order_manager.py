STATUSES = ["new", "shipped", "cancelled"]

def log_action(func):
    """Print a message before and after the function runs."""
    def wrapper(*args, **kwargs):
        print(f"Running {func.__name__}...")
        result = func(*args, **kwargs)
        if result:
            print(f"{func.__name__} finished successfully")
        else:
            print(f"{func.__name__} failed")
        return result
    return wrapper


def validate_text(text: str) -> bool:
    return bool(text.strip())


def validate_positive_number(value: str) -> bool:
    try:
        return float(value) > 0
    except ValueError:
        return False


def validate_id(order_id: str) -> bool:
    return order_id.isdigit()


def find_order(orders: list, order_id: int) -> dict | None:
    for order in orders:
        if order["id"] == order_id:
            return order
    return None


@log_action
def add_order(orders: list, customer: str, product: str, quantity: int, price: float) -> bool:
    if not validate_text(customer) or not validate_text(product):
        return False
    if quantity <= 0 or price <= 0:
        return False

    if not orders:
        new_id = 1
    else:
        new_id = max([order["id"] for order in orders]) + 1

    orders.append({
        "id": new_id,
        "customer": customer.strip(),
        "product": product.strip(),
        "quantity": quantity,
        "price": price,
        "status": "new",
    })
    return True


@log_action
def update_status(orders: list, order_id: int, new_status: str) -> bool:
    order = find_order(orders, order_id)
    if order is None or new_status not in STATUSES:
        return False
    order["status"] = new_status
    return True


@log_action
def cancel_order(orders: list, order_id: int) -> bool:
    order = find_order(orders, order_id)
    if order is None or order["status"] == "cancelled":
        return False
    order["status"] = "cancelled"
    return True


def order_total(order: dict) -> float:
    return order["quantity"] * order["price"]


def sort_by_total(orders: list) -> list:
    """Most expensive orders first."""
    return sorted(orders, key=lambda order: order_total(order), reverse=True)


def filter_by_status(orders: list, status: str) -> list:
    return list(filter(lambda order: order["status"] == status, orders))



def show_orders(orders: list) -> None:
    if not orders:
        print("No orders found")
        return

    for order in orders:
        print("----------------------------------")
        print(f"Order ID: {order['id']}")
        print(f"Customer: {order['customer']}")
        print(f"Product:  {order['product']}")
        print(f"Quantity: {order['quantity']}")
        print(f"Price:    {order['price']}")
        print(f"Total:    {order_total(order)}")
        print(f"Status:   {order['status']}")
    print("----------------------------------")


def print_menu():
    print("====Order list====")
    print("1. Add order")
    print("2. Update order status")
    print("3. Cancel order")
    print("4. Show all orders")
    print("5. Show orders by total (high to low)")
    print("6. Show orders by status")
    print("Q. Exit")



def main():
    orders = [
        {"id": 1, "customer": "Daniel", "product": "Chair", "quantity": 2, "price": 150.0, "status": "new"},
        {"id": 2, "customer": "Noam", "product": "Table", "quantity": 1, "price": 900.0, "status": "shipped"},
        {"id": 3, "customer": "Daniel", "product": "Lamp", "quantity": 3, "price": 80.0, "status": "new"},
    ]

    while True:
        print_menu()
        choice = input("Choose: ").strip().lower()

        if choice == "1":
            customer = input("Enter customer name: ")
            product = input("Enter product: ")
            quantity = input("Enter quantity: ")
            price = input("Enter price: ")

            if not validate_text(customer) or not validate_text(product):
                print("Names can't be empty")
                continue
            if not quantity.isdigit() or not validate_positive_number(price):
                print("Quantity and price must be positive numbers")
                continue

            add_order(orders, customer, product, int(quantity), float(price))

        elif choice == "2":
            order_id = input("Enter order ID: ")
            if not validate_id(order_id):
                print("Invalid order ID")
                continue

            new_status = input(f"Enter new status {STATUSES}: ").strip().lower()
            if not update_status(orders, int(order_id), new_status):
                print("Order not found or invalid status")

        elif choice == "3":
            order_id = input("Enter order ID: ")
            if not validate_id(order_id):
                print("Invalid order ID")
                continue

            if not cancel_order(orders, int(order_id)):
                print("Order not found or already cancelled")

        elif choice == "4":
            show_orders(orders)

        elif choice == "5":
            show_orders(sort_by_total(orders))

        elif choice == "6":
            status = input(f"Enter status {STATUSES}: ").strip().lower()
            show_orders(filter_by_status(orders, status))

        elif choice == "q":
            print("Bye!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()