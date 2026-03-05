from tasks import Task

class Project:
    def __init__(self, title):
        self.title = title
        self.tasks = []

    def add_task(self, title):
        task = Task(title)
        self.tasks.append(task)

    def complete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.complete()

    def to_dict(self):
        return {
            "title": self.title,
            "tasks": [task.to_dict() for task in self.tasks]
        }

    def __str__(self):
        return f"Project: {self.title}"