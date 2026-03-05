class Task:
    id_counter = 1

    def __init__(self, title, completed=False):
        self.id = Task.id_counter
        Task.id_counter += 1
        self.title = title
        self.completed = completed

    def complete(self):
        self.completed = True

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed
        }

    def __str__(self):
        status = "✓" if self.completed else "✗"
        return f"[{status}] {self.title}"