# Hotel Room Booking System in Python

# Dictionary to store room details
rooms = {
    101: {"type": "Single", "price": 1000, "is_booked": False,
          "guest_name": "", "days": 0, "total_bill": 0},
    102: {"type": "Single", "price": 1000, "is_booked": False,
          "guest_name": "", "days": 0, "total_bill": 0},
    201: {"type": "Double", "price": 1800, "is_booked": False,
          "guest_name": "", "days": 0, "total_bill": 0},
    202: {"type": "Double", "price": 1800, "is_booked": False,
          "guest_name": "", "days": 0, "total_bill": 0},
    301: {"type": "Deluxe", "price": 2500, "is_booked": False,
          "guest_name": "", "days": 0, "total_bill": 0},
    302: {"type": "Deluxe", "price": 2500, "is_booked": False,
          "guest_name": "", "days": 0, "total_bill": 0}
}


def show_all_rooms():
    print("\n===== ROOM LIST =====")
    print("Room\tType\t\tPrice/Day\tStatus")
    print("----------------------------------------------")
    for room_no, info in rooms.items():
        status = "Booked" if info["is_booked"] else "Available"
        room_type = info["type"]
        price = info["price"]
        # format type column for nice alignment
        if len(room_type) < 6:
            room_type += "\t"
        print(f"{room_no}\t{room_type}\t{price}\t\t{status}")


def book_room():
    try:
        room_no = int(input("Enter room number to book: "))
    except ValueError:
        print("Invalid input! Room number should be a number.")
        return

    if room_no not in rooms:
        print("Room does not exist!")
        return

    room = rooms[room_no]

    if room["is_booked"]:
        print("Sorry, this room is already booked.")
        return

    guest_name = input("Enter guest name: ")
    try:
        days = int(input("Enter number of days to stay: "))
    except ValueError:
        print("Invalid input! Days should be a number.")
        return

    total_bill = days * room["price"]

    room["is_booked"] = True
    room["guest_name"] = guest_name
    room["days"] = days
    room["total_bill"] = total_bill

    print("\nRoom booked successfully!")
    print(f"Guest Name  : {guest_name}")
    print(f"Room Number : {room_no}")
    print(f"Room Type   : {room['type']}")
    print(f"Days        : {days}")
    print(f"Total Bill  : Rs. {total_bill}")


def checkout_room():
    try:
        room_no = int(input("Enter room number to check-out: "))
    except ValueError:
        print("Invalid input! Room number should be a number.")
        return

    if room_no not in rooms:
        print("Room does not exist!")
        return

    room = rooms[room_no]

    if not room["is_booked"]:
        print("This room is not currently booked.")
        return

    print("\n===== CHECK-OUT DETAILS =====")
    print(f"Guest Name  : {room['guest_name']}")
    print(f"Room Number : {room_no}")
    print(f"Room Type   : {room['type']}")
    print(f"Days Stayed : {room['days']}")
    print(f"Total Bill  : Rs. {room['total_bill']}")
    print("Guest checked out successfully.")

    # Reset room details
    room["is_booked"] = False
    room["guest_name"] = ""
    room["days"] = 0
    room["total_bill"] = 0


def view_guest_details():
    try:
        room_no = int(input("Enter room number to view details: "))
    except ValueError:
        print("Invalid input! Room number should be a number.")
        return

    if room_no not in rooms:
        print("Room does not exist!")
        return

    room = rooms[room_no]

    if not room["is_booked"]:
        print("This room is not booked. No guest details available.")
        return

    print("\n===== GUEST DETAILS =====")
    print(f"Guest Name  : {room['guest_name']}")
    print(f"Room Number : {room_no}")
    print(f"Room Type   : {room['type']}")
    print(f"Days Stayed : {room['days']}")
    print(f"Total Bill  : Rs. {room['total_bill']}")


# Main program loop
while True:
    print("\n========== HOTEL ROOM BOOKING SYSTEM ==========")
    print("1. Show all rooms")
    print("2. Book a room")
    print("3. Check-out a room")
    print("4. View guest details")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        show_all_rooms()
    elif choice == '2':
        book_room()
    elif choice == '3':
        checkout_room()
    elif choice == '4':
        view_guest_details()
    elif choice == '5':
        print("Thank you for using Hotel Room Booking System.")
        break
    else:
        print("Invalid choice! Please enter a number between 1 and 5.")
