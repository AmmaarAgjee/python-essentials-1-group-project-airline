# Airline Reservation System
# Python Essentials 1 Group Project

# Shared data structures
flights = {}
passengers = {}
bookings = {}

# Workstream A - Flights & Seats
# Adds a new flight and creates its seat map.
def add_flight():
    pass

# Workstream A - Flights & Seats
# Converts a seat label such as 2C into row and column indexes.
def seat_label_to_index():
    pass

# Workstream A - Flights & Seats
# Counts taken seats and total seats.
def seat_count():
    pass

# Workstream B - People & Bookings
# Registers a new passenger.
def register_passenger():
    pass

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
    