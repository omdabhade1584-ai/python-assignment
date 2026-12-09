# Q1. Movie Ticket Booking System (Easy – 5 Marks)
# Create a Python program for a movie ticket booking system.
# 1. Accept the following details from the user:
# o Customer Name
# o Number of Tickets
# o Ticket Price
# 2. Calculate and display the total ticket cost.
# 3. Handle the following errors using exception handling:
# o Customer name should not be empty.
# o Number of tickets should be greater than 0.
# o Ticket price should be greater than 0.
# o Invalid input type.

def book_movie_ticket():
    try:
        # Accept customer name
        customer_name = input("Enter customer name: ").strip()
        if not customer_name:
            raise ValueError("Customer name should not be empty.")

        # Accept number of tickets
        tickets_input = input("Enter number of tickets: ").strip()
        try:
            number_of_tickets = int(tickets_input)
        except ValueError:
            raise ValueError("Number of tickets must be a valid integer.")

        if number_of_tickets <= 0:
            raise ValueError("Number of tickets should be greater than 0.")

        # Accept ticket price
        price_input = input("Enter ticket price: ").strip()
        try:
            ticket_price = float(price_input)
        except ValueError:
            raise ValueError("Ticket price must be a valid number.")

        if ticket_price <= 0:
            raise ValueError("Ticket price should be greater than 0.")

        # Calculate total cost
        total_cost = number_of_tickets * ticket_price

        # Display booking summary
        print("\n----- Booking Summary -----")
        print(f"Customer Name     : {customer_name}")
        print(f"Number of Tickets : {number_of_tickets}")
        print(f"Ticket Price      : {ticket_price:.2f}")
        print(f"Total Ticket Cost : {total_cost:.2f}")
        print("---------------------------")

    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    book_movie_ticket()