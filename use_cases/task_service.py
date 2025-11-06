
from domain.task import Task

class TaskService:
    def __init__(self, repository):
        self.repository = repository

    def create_task(self, description):
        task = Task(description)
        self.repository.add(task)
        return task

    def list_tasks(self):
        return self.repository.list()

    def delete_task(self, task_id):
        self.repository.delete(task_id)
