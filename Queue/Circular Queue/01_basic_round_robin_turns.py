# Basic 1: Circular rotation of player turns
players = ["Asha", "Dev", "Ira"]
front = 0

for turn in range(7):
    print("Turn", turn + 1, ":", players[front])
    front = (front + 1) % len(players)
