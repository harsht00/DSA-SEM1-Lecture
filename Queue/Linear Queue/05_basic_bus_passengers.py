# Basic 5: Passengers board in FIFO order
passengers = ["Passenger A", "Passenger B", "Passenger C", "Passenger D"]

while passengers:
    passenger = passengers.pop(0)
    print(passenger, "boarded the bus")
