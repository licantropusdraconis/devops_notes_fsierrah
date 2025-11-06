
import json
import os
from domain.repository import TaskRepository
from domain.task import Task

class FileTaskRepository(TaskRepository):
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        if not os.path.exists(self.filename):
            with open(self.filename, "w") as f:
                json.dump([], f)

    def _load(self):
        with open(self.filename, "r") as f:
            return json.load(f)

    def _save(self, tasks):
        with open(self.filename, "w") as f:
            json.dump(tasks, f, indent=2)

    def add(self, task):
        tasks = self._load()
        tasks.append({"id": task.id, "description": task.description})
        self._save(tasks)

    def list(self):
        return self._load()

    def delete(self, task_id):
        tasks = self._load()
        new_tasks = [t for t in tasks if t["id"] != task_id]
        if len(tasks) == len(new_tasks):
            raise ValueError("Task not found")
        self._save(new_tasks)

    def clear(self):
        self._save([])
