
from abc import ABC, abstractmethod

class TaskRepository(ABC):
    @abstractmethod
    def add(self, task): pass

    @abstractmethod
    def list(self): pass

    @abstractmethod
    def delete(self, task_id): pass
