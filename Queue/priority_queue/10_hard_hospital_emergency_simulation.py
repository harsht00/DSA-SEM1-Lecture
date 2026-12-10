class PriorityQueue:
    def __init__(self):
        self.items = []
        self.sequence = 0

    def add(self, patient, urgency):
        self.items.append((urgency, self.sequence, patient))
        self.sequence += 1
        self.items.sort(key=lambda item: (item[0], item[1]))

    def treat_next(self):
        if not self.items:
            print("No patients waiting")
            return
        urgency, _, patient = self.items.pop(0)
        print(f"Treating {patient}; urgency {urgency}")

    def show_waiting(self):
        print("Waiting list:", [(p, u) for u, _, p in self.items])

er = PriorityQueue()
events = [
    ("add", "Patient A", 3), ("add", "Patient B", 1),
    ("add", "Patient C", 2), ("treat", None, None),
    ("add", "Patient D", 1), ("show", None, None),
    ("treat", None, None), ("treat", None, None), ("treat", None, None)
]
for action, patient, urgency in events:
    if action == "add":
        er.add(patient, urgency)
    elif action == "treat":
        er.treat_next()
    else:
        er.show_waiting()
