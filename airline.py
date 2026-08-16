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
    booking_id = input("Booking ID: ").strip()
    if not booking_id:
        print("Booking ID cannot be blank.")
        return
    if booking_id not in bookings:
        print(f"Booking {booking_id} not found.")
        return

    booking = bookings[booking_id]
    flight_id = booking["flight"]
    seat = booking["seat"]

    row, col = seat_label_to_index(seat)
    flights[flight_id]["seats"][row][col] = " "
    del bookings[booking_id]

    print(f"Booking {booking_id} cancelled. Seat {seat} on {flight_id} is free.")

    result = promote_from_waitlist(flight_id, seat)
    if result:
        print(f"WAITLIST: {result.passenger_id} has been automatically booked "
              f"into seat {result.seat} (booking {result.booking_id}).")

# Workstream B - People & Bookings
# Changes a passenger's seat.
def change_seat():
     booking_id = input("Booking ID: ").strip()
    if not booking_id:
        print("Booking ID cannot be blank.")
        return
    if booking_id not in bookings:
        print(f"Booking {booking_id} not found.")
        return

    new_seat = input("New seat (e.g. 2C): ").strip().upper()
    if not new_seat:
        print("Seat cannot be blank.")
        return
    if len(new_seat) < 2 or not new_seat[:-1].isdigit() or not new_seat[-1].isalpha():
        print(f"Invalid seat format: {new_seat}")
        return

    booking = bookings[booking_id]
    flight_id = booking["flight"]
    old_seat = booking["seat"]
    flight = flights[flight_id]

    row, col = seat_label_to_index(new_seat)
    if row >= len(flight["seats"]) or col >= len(flight["seats"][0]):
        print(f"Seat {new_seat} does not exist on this flight.")
        return
    if flight["seats"][row][col] == "X":
        print(f"Seat {new_seat} is already taken.")
        return

    old_row, old_col = seat_label_to_index(old_seat)
    flight["seats"][old_row][old_col] = " "
    flight["seats"][row][col] = "X"
    booking["seat"] = new_seat

    print(f"{booking_id}: seat changed from {old_seat} to {new_seat}")

# Workstream C - Waitlist & Reports 
# Adds a passenger to a flight waitlist.
def add_to_waitlist(passenger_id, flight_id):
    waitlist = flights[flight_id].setdefault("waitlist", [])
    if passenger_id in waitlist:
        print(f"{passenger_id} is already on the {flight_id} waitlist.")
        return
    waitlist.append(passenger_id)
    print(f"{passenger_id} added to the {flight_id} waitlist at position {len(waitlist)}.")

# Workstream C - Waitlist & Reports
# Displays the flight manifest. 
def display_manifest():
    flight_id = input("Flight ID: ").strip()
    if not flight_id:
        print("Flight ID cannot be blank.")
        return
    if flight_id not in flights:
        print(f"Flight {flight_id} not found.")
        return

    flight_bookings = [
        (bk_id, bk["seat"], bk["passenger"])
        for bk_id, bk in bookings.items() if bk["flight"] == flight_id
    ]
    if not flight_bookings:
        print(f"No bookings found for flight {flight_id}.")
    else:
        flight_bookings.sort(key=lambda b: (int(b[1][:-1]), b[1][-1]))
        for bk_id, seat, pass_id in flight_bookings:
            print(f"{bk_id} | {seat} | {pass_id} - {passengers[pass_id]['name']}")

    waitlist = flights[flight_id].get("waitlist", [])
    if waitlist:
        for pass_id in waitlist:
            print(f"Waiting: {pass_id} - {passengers[pass_id]['name']}")
    else:
        print("(waitlist empty)")

# Workstream C - Waitlist & Reports
# Displays the airline revenue report.
def display_revenue_report():
    if not flights:
        print("No flights in the system yet.")
        return

    total_revenue = 0.0
    total_waitlisted = 0
    fullest_flight_id = None
    fullest_occupancy = -1

    for flight_id, flight in flights.items():
        taken, total = seat_count(flight_id)
        occupancy = (taken / total * 100) if total else 0
        revenue = taken * flight["price"]

        print(f"{flight_id} | {flight['origin']} -> {flight['dest']} | "
              f"{taken} of {total} sold | {occupancy:.1f}% full | R{revenue:.2f}")

        total_revenue += revenue
        total_waitlisted += len(flight.get("waitlist", []))
        if occupancy > fullest_occupancy:
            fullest_occupancy = occupancy
            fullest_flight_id = flight_id

    print(f"\nTotal revenue: R{total_revenue:.2f}")
    print(f"Fullest flight: {fullest_flight_id} ({fullest_occupancy:.1f}% full)")
    print(f"Total passengers on waitlists: {total_waitlisted}")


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
    