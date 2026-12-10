tasks = [(3, "Clean desk"), (1, "Submit assignment"), (2, "Reply to email")]
tasks.sort()
for priority, task in tasks:
    print("Doing:", task, "| Priority:", priority)
