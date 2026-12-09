# Basic 2: Printer job queue (FIFO)
print_queue = []

print_queue.append("Assignment.pdf")
print_queue.append("Resume.docx")
print_queue.append("Report.pdf")

while print_queue:
    job = print_queue.pop(0)
    print("Printing:", job)
