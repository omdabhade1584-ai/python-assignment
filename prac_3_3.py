# Q3. Online Shopping Order Management System (Difficult – 8 Marks)
# Create a Python program for an online shopping order system.
# 1. Create a class named Order with:
# o Order ID
# o Product Name
# o Quantity
# o Available Stock
# 2. Create the following methods:
# o place_order()
# o update_stock()
# o display_order()
# 3. Handle the following exceptions:
# o Invalid Order ID
# o Quantity less than or equal to zero
# o Ordered quantity greater than available stock
# 4. Create two threads:
# o Order Processing Thread
# o Stock Update Thread
# 5. Display the updated stock after order processing.

import threading


class Order:
    """Class representing an order with validation and stock handling."""

    def __init__(self, order_id, product_name, quantity, available_stock):
        # Validate Order ID is numeric and positive
        if not str(order_id).isdigit() or int(order_id) <= 0:
            raise ValueError("Invalid Order ID. It must be a positive numeric value.")

        # Validate Quantity > 0
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        # Validate ordered quantity does not exceed available stock
        if quantity > available_stock:
            raise ValueError(
                f"Ordered quantity ({quantity}) exceeds available stock ({available_stock})."
            )

        self.order_id = int(order_id)
        self.product_name = product_name
        self.quantity = quantity
        self.available_stock = available_stock
        self.order_status = "PENDING"
        # Lock used to safely update stock in multithreaded environment
        self.lock = threading.Lock()

    def place_order(self):
        """Simulates placing the order."""
        print(f"\n[Order Processing] Placing order {self.order_id} "
              f"for {self.quantity} unit(s) of '{self.product_name}'...")
        self.order_status = "PLACED"
        print(f"[Order Processing] Order {self.order_id} status: {self.order_status}")

    def update_stock(self):
        """Updates stock after order processing (thread-safe)."""
        with self.lock:
            print(f"\n[Stock Update] Current stock before update: {self.available_stock}")
            self.available_stock -= self.quantity
            print(f"[Stock Update] Stock after update: {self.available_stock}")

    def display_order(self):
        """Displays order details."""
        print("\n----- Order Details -----")
        print(f"Order ID        : {self.order_id}")
        print(f"Product Name    : {self.product_name}")
        print(f"Quantity        : {self.quantity}")
        print(f"Order Status    : {self.order_status}")
        print(f"Updated Stock   : {self.available_stock}")
        print("-------------------------")


def main():
    try:
        order_id = input("Enter Order ID: ").strip()
        product_name = input("Enter Product Name: ").strip()
        quantity = int(input("Enter Quantity: ").strip())
        available_stock = int(input("Enter Available Stock: ").strip())

        # Create Order object (validation happens in constructor)
        order = Order(order_id, product_name, quantity, available_stock)

        # Thread 1: Order Processing
        t1 = threading.Thread(target=order.place_order)

        # Thread 2: Stock Update
        t2 = threading.Thread(target=order.update_stock)

        t1.start()
        t2.start()

        t1.join()
        t2.join()

        # Display final order details including updated stock
        order.display_order()

    except ValueError as e:
        # Catches both int conversion errors and custom validation errors
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()