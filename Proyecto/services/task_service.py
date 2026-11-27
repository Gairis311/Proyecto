from repositories.task_repository import TaskRepository
from models.task import Task

class TaskService:
    def __init__(self):
        self.repository = TaskRepository()

    def get_all_tasks(self):
        return self.repository.get_all()

    def create_task(self, title, description):
        if not title.strip():
            raise ValueError("El título no puede estar vacío")
        new_task = Task(0, title, description)
        return self.repository.create(new_task)