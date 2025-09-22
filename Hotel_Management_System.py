# Dictionary to store guests
guests = []
serial_no = 1  # Auto-incrementing ID for guests

# Dictionary to track rooms
rooms = {
    "Single": [101, 102, 103],  # Available Single rooms
    "Double": [201, 202, 203],  # Available Double rooms
    "Suite": [301, 302, 303],   # Available Suite rooms
}

def availability():
    """Display available rooms."""
    print("\nAvailable Rooms:")
    for room_type, available_rooms in rooms.items():
        print(room_type + ": " + ", ".join(map(str, available_rooms)))

def add_guest():
    """Add a new guest."""
    global serial_no

    # Collect guest details
    name = input("Enter the guest's name: ")
    age = int(input("Enter the guest's age: "))
    phone = input("Enter the guest's phone number: ")
    email = input("Enter the guest's email address: ")

    # Display available rooms and assign a room
    availability()
    room_type = input("Choose a room type (Single/Double/Suite): ").capitalize()
    if room_type not in rooms or not rooms[room_type]:
        print("No available rooms of this type.")
        return

    # Assign the first available room
    room_number = rooms[room_type].pop(0)  # Remove the room from available list

    # Record check-in time
    check_in_time = time.strftime("%Y-%m-%d %H:%M:%S")

    # Create a guest dictionary
    guest = {
        "id": serial_no,
        "name": name,
        "age": age,
        "phone": phone,
        "email": email,
        "room_number": room_number,
        "room_type": room_type,
        "check_in_time": check_in_time,
        "checked_out": False,
    }
    guests.append(guest)
    serial_no += 1
    print(f"Guest '{name}' added successfully. Assigned Room {room_number} ({room_type}).")
    print("Check-In Time: " + check_in_time)

def display_guests():
    """Display all guests."""
    if not guests:
        print("No guests registered yet.")
        return

    print("\nGuest List:")
    for guest in guests:
        status = "Checked Out" if guest["checked_out"] else "Checked In"
        print(
            f"ID: {guest['id']}, Name: {guest['name']}, Age: {guest['age']}, "
            f"Room: {guest['room_number']} ({guest['room_type']}), Check-In: {guest['check_in_time']}, Status: {status}"
        )

def check_out_guest():
    """Mark a guest as checked out."""
    display_guests()
    try:
        guest_id = int(input("Enter the ID of the guest to check out: "))
        for guest in guests:
            if guest["id"] == guest_id:
                guest["checked_out"] = True
                # Free the room
                room_type = guest["room_type"]
                rooms[room_type].append(guest["room_number"])  # Add the room back to available rooms
                print(f"Guest with ID {guest_id} has been checked out. Room {guest['room_number']} is now available.")
                return
        print("Guest not found.")
    except ValueError:
        print("Invalid input. Please enter a numeric guest ID.")

def run():
    """Run the hotel management system."""
    while True:
        print("\nHotel Management System")
        print("1. Add Guests")
        print("2. View Guest List")
        print("3. Check Out Guest")
        print("4. Exit")

        choice = input("Enter your choice (1/2/3/4): ")

        if choice == "1":
            add_guest()
        elif choice == "2":
            display_guests()
        elif choice == "3":
            check_out_guest()
        elif choice == "4":
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# Run the hotel management system
if __name__ == "__main__":
    import time  # Import time module for timestamps
    run()