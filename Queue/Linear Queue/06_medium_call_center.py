# Medium 1: Call center using a linear queue
calls = []
front = 0

def receive_call(name):
    calls.append(name)
    print(name, "joined the waiting queue")

def answer_call():
    global front
    if front == len(calls):
        print("No calls waiting")
    else:
        print("Answering call from", calls[front])
        front += 1

receive_call("Riya")
receive_call("Sameer")
receive_call("Neha")
answer_call()
answer_call()
print("Waiting calls:", calls[front:])
