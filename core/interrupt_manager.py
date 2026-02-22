import asyncio

class InterruptManager:
    def __init__(self):
        self.current_task = None

    def cancel_previous(self):
        if self.current_task and not self.current_task.done():
            self.current_task.cancel()

    def set_task(self, task):
        self.current_task = task