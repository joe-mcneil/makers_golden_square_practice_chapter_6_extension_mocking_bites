class TaskList:
    def __init__(self):
        self.tasks = []

    def add(self, task):
        self.tasks.append(task)

    def all(self):
        return self.tasks

    def all_complete(self):
        if len(self.tasks) == 0:
            return False
        return all([task.is_complete() for task in self.tasks])

from unittest.mock import Mock

fake_object = Mock()
print(fake_object.greet("Kay"))
print(fake_object.greet.assert_called())
print(fake_object.greet.assert_called_with("Kay"))