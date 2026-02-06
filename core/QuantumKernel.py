class QuantumKernel:

    def __init__(self, scheduler, executor):
        self.scheduler = scheduler
        self.executor = executor

    def run(self, job):
        self.scheduler.schedule(job)
        return self.executor.execute(job)
