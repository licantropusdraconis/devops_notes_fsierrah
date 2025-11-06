
import uuid

class Task:
    def __init__(self, description):
        self.id = str(uuid.uuid4())
        self.description = description
