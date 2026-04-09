import unittest
import os
import json
from src.main.task_manager import TaskManager

class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.test_file = 'test_tasks.json'
        self.manager = TaskManager(self.test_file)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_add_task(self):
        task = self.manager.add_task("Test Task", "Test Description")
        self.assertEqual(task['title'], "Test Task")
        self.assertEqual(len(self.manager.list_tasks()), 1)

    def test_complete_task(self):
        task = self.manager.add_task("Finish Git Setup")
        self.manager.complete_task(task['id'])
        tasks = self.manager.list_tasks()
        self.assertEqual(tasks[0]['status'], 'done')

if __name__ == '__main__':
    unittest.main()
