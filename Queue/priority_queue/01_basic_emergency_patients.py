patients = [(2, "Rohan"), (1, "Asha"), (3, "Kunal")]
patients.sort()
while patients:
    priority, name = patients.pop(0)
    print("Treating:", name, "| Priority:", priority)
