from projects import Project

class User:
    def __init__(self, name):
        self.name = name
        self.projects = []

    def add_project(self, title):
        project = Project(title)
        self.projects.append(project)

    def get_project(self, title):
        for project in self.projects:
            if project.title == title:
                return project
        return None

    def to_dict(self):
        return {
            "name": self.name,
            "projects": [p.to_dict() for p in self.projects]
        }

    def __str__(self):
        return f"User: {self.name}"