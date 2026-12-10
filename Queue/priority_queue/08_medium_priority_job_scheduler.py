class JobScheduler:
    def __init__(self):
        self.jobs = []

    def add_job(self, job_name, priority):
        self.jobs.append((priority, job_name))
        self.jobs.sort()

    def run_next(self):
        if not self.jobs:
            print("No jobs available")
        else:
            priority, name = self.jobs.pop(0)
            print(f"Running {name} (priority {priority})")

scheduler = JobScheduler()
scheduler.add_job("Backup", 3)
scheduler.add_job("Security scan", 1)
scheduler.add_job("Update report", 2)
scheduler.run_next()
scheduler.run_next()
