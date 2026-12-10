class TriageQueue:
    def __init__(self):
        self.patients = []

    def add_patient(self, name, urgency):
        self.patients.append((urgency, name))
        self.patients.sort(key=lambda item: item[0])

    def call_next(self):
        if not self.patients:
            print("No patients waiting")
            return
        urgency, name = self.patients.pop(0)
        print("Call", name, "- urgency level", urgency)

triage = TriageQueue()
triage.add_patient("Patient A", 3)
triage.add_patient("Patient B", 1)
triage.add_patient("Patient C", 2)
triage.call_next()
triage.call_next()
