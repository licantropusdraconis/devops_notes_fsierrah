
import unittest
from use_cases.task_service import TaskService
from infrastructure.file_repository import FileTaskRepository

class TestTaskService(unittest.TestCase):
    def setUp(self):
        self.repo = FileTaskRepository("test_tasks.json")
        self.repo.clear()
        self.service = TaskService(self.repo)

    def test_create_task(self):
        task = self.service.create_task("Comprar leche")
        self.assertEqual(task.description, "Comprar leche")

    def test_list_tasks_empty(self):
        self.assertEqual(self.service.list_tasks(), [])

    def test_list_tasks_with_items(self):
        self.service.create_task("Tarea 1")
        self.service.create_task("Tarea 2")
        self.assertEqual(len(self.service.list_tasks()), 2)

    def test_delete_task(self):
        task = self.service.create_task("Eliminarme")
        self.service.delete_task(task.id)
        self.assertEqual(len(self.service.list_tasks()), 0)

    def test_delete_nonexistent_task(self):
        with self.assertRaises(ValueError):
            self.service.delete_task("no-existe")
