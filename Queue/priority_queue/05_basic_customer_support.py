tickets = [(2, "Password reset"), (1, "Payment failed"), (3, "General query")]
tickets.sort()
for priority, ticket in tickets:
    print("Resolve:", ticket, "| Priority:", priority)
