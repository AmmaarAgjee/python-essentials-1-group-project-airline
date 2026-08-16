# python-essentials-1-group-project-airline
# SkyLink Reservations

Console airline reservation system: flights with a real seat map (list of lists), passengers, bookings, cancellations, automatic waitlist promotion, and a revenue report.

## Menu

```
===== SKYLINK RESERVATIONS =====
1. Add a flight
2. Register a passenger
3. View seat map
4. Book a seat
5. Cancel a booking
6. Change a seat
7. Flight manifest
8. Revenue report
9. Exit
Choose an option (1-9):
```

## Data Structures

```python
flights = {
    "F1": {"origin": "JNB", "dest": "CPT", "price": 1500.0,
           "seats": [["X", " ", " ", "X"],
                     [" ", " ", "X", " "],
                     [" ", " ", " ", " "]],
           "waitlist": []},
}

passengers = {"P1": {"name": "Lisa"}, "P2": {"name": "Kuhle"}}

bookings = {"BK1": {"passenger": "P1", "flight": "F1", "seat": "1A"}}
```

## Rules

1. **Add a flight** — blank-guard origin/destination; price positive number; rows 1-9, seats/row 1-6; auto ID `F1, F2...`
   `Added F1: JNB -> CPT | R1500.00 | 3 rows x 4 seats`
2. **Register a passenger** — blank name rejected; auto ID `P1, P2...`; duplicates allowed
   `Registered P1: Lisa`
3. **View seat map** — handle not-found; render grid exactly; `Seats taken: n of m (p% full)`
4. **Book a seat** — validate passenger + flight; if full, offer waitlist; else validate seat format/exists/free/no duplicate booking; mark X; auto ID `BK1, BK2...`
5. **Cancel a booking** — handle not-found; free seat, delete booking
   `Booking BK3 cancelled. Seat 2C on F1 is free.`
   then, if waitlist non-empty, promote first passenger:
   `WAITLIST: P5 has been automatically booked into seat 2C (booking BK9).`
6. **Change a seat** — validate new seat as in booking; free old, take new
   `BK2: seat changed from 1B to 3D`
7. **Flight manifest** — bookings ordered by seat: `BK1 | 1A | P1 - Lisa`; then waitlist in order or `(waitlist empty)`
8. **Revenue report** — per flight: ID, route, sold of total, occupancy % (1 decimal), revenue `R12345.00`; then total revenue, fullest flight by occupancy, total waitlisted passengers
9. **Exit** — goodbye message; only exit path. Anything else: `Invalid choice, please enter 1-9.`

## Contributors

| Name | GitHub Username | Workstream |
|---|---|---|
| | | A — Flights & seats |
| | | B — People & bookings |
| | | C — Waitlist & reports |