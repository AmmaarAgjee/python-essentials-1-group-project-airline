# Airline Reservation System
# Python Essentials 1 Group Project

# Shared data structures
flights = {}
passengers = {}
bookings = {}

# Workstream A - Flights & Seats
# Adds a new flight and creates its seat map.
def add_flight():
    origin = input("enter origin: ")
    while origin == "":
        print("origin cannot be blank.")
        origin = input("enter origin: ").strip()

    destination = input("enter destination: ")
    while destination == "":
        print("destination cannot be blank.")
        destination = input("enter destination: ").strip()

    while True:
        try:
            price = float(input("enter price: "))
            if price > 0:
                continue
            print("price must be greater than 0.")
        except ValueError:
            print("price must be a valid number.")

    while True:
        try:
            rows = int(input("enter number of rows: "))
            if 1 <= rows <= 9:
                continue
            print("Rows must be between 1 and 9.")
        except ValueError:
            print("Please enter a whole number.")

            while True:
                try:
                    seats_per_row = int(input("enter number of seats per row: "))
                    if 1 <= seats_per_row <= 6:
                       continue
                    print("Seats per row must be between 1 and 6.")
                except ValueError:
                    print("Please enter a whole number.")

                    seats = []

                    for row in range(rows):
                        row_seats = []
                        for seat in range(seats_per_row):
                            row_seats.append(" ")
                        seats.append(row_seats)

                        flight_id = "F" + str(len(flights) + 1)

                        flights[flight_id] = {
                            "origin": origin,
                            "destination": destination,
                            "price": price,
                            "seats": seats,
                            "waitlist": []
                        }

                        print(f"Flight {flight_id} added successfully from {origin} to {destination} at R{price:.2f} {rows} rows and {seats_per_row} seats per row.")

# Workstream A - Flights & Seats
# Converts a seat label such as 2C into row and column indexes.
def seat_label_to_index(label):
    # Convert a seat label like '2C' to zero-based (row_index, col_index).
    if not isinstance(label, str):
        return (None, None)

    label = label.strip().upper()

    # Expect labels like '1A' .. '9F' (one digit row and one letter column)
    if len(label) != 2:
        return (None, None)

    row_char, col_char = label[0], label[1]
    if not row_char.isdigit() or not col_char.isalpha():
        return (None, None)

    row_index = int(row_char) - 1
    col_index = ord(col_char) - ord('A')

    if (row_index < 0) or (row_index > 8) or (col_index < 0) or (col_index > 5):
        return (None, None)

    return (row_index, col_index)
    
# Workstream A - Flights & Seats
# Counts taken seats and total seats.
def seat_count(seats):
    taken = 0
    total = 0
    for row in seats:
        for seat in row:
            total += 1
            if seat != " ":
                taken += 1
    return taken, total

# Workstream B - People & Bookings
# Registers a new passenger.
def register_passenger():
    while True:
        name = input("Enter passenger name: ").strip()
        if name == "":
            print("Name cannot be blank.")
            continue
        passenger_id = "P" + str(len(passengers) + 1)
        passengers[passenger_id] = {"name": name}
        print(f"Passenger {name} registered successfully with ID {passenger_id}: {name}.")


# Workstream B - People & Bookings
# Books a passenger into a seat.
def book_seat():
    pass

# Workstream B - People & Bookings
# Cancels an existing booking.
def cancel_booking():
    pass

# Workstream B - People & Bookings
# Changes a passenger's seat.
def change_seat():
    pass

# Workstream C - Waitlist & Reports 
# Adds a passenger to a flight waitlist.
def add_to_waitlist():
    pass

# Workstream C - Waitlist & Reports
# Displays the flight manifest. 
def display_manifest():
    pass

# Workstream C - Waitlist & Reports
# Displays the airline revenue report.
def display_revenue_report():
    pass

# Main Menu
while True:
    print("\nAirline Reservation System")
    print("1. Add Flight")
    print("2. Register Passenger")
    print("3. Book Seat")
    print("4. Cancel Booking")
    print("5. Change Seat")
    print("6. Add to Waitlist")
    print("7. Display Manifest")
    print("8. Display Revenue Report")
    print("9. Exit")

    choice = input("Enter your choice (1-9): ")

    if choice == "9":
        print("Goodbye!")
        break

    print("Option not implemented yet. Please select another option.")
