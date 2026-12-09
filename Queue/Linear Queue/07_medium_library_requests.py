# Medium 2: Process book requests in FIFO order
requests = []
front = 0

def add_request(student, book):
    requests.append((student, book))

def process_request():
    global front
    if front >= len(requests):
        print("No pending requests")
        return
    student, book = requests[front]
    front += 1
    print(f"Issue '{book}' to {student}")

add_request("Aditi", "Python Basics")
add_request("Rahul", "Data Structures")
add_request("Meera", "Database Systems")

process_request()
process_request()
print("Pending requests:", requests[front:])
