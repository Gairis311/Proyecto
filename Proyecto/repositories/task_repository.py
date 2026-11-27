from models.task import Task

class TaskRepository:
    def __init__(self):
        self._tasks = []
        self._counter = 1
        self.create(Task(0, "Estudiar POO", "Repasar clases"))
        self.create(Task(0, "Hacer Actividad 5", "Treeview + crear"))

    def get_all(self):
        return self._tasks

    def create(self, task):
        task.id = self._counter
        self._counter += 1
        self._tasks.append(task)
        return task