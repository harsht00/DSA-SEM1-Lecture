jobs = [(2, "Class notes"), (1, "Exam hall ticket"), (3, "Old photos")]
jobs.sort()
while jobs:
    priority, job = jobs.pop(0)
    print("Printing:", job)
