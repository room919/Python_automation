import json
import os

class TaskManager:
    def __init__(self, storage_file='tasks.json'):
        self.storage_file = storage_file
        self.tasks = self._load_tasks()

    def _load_tasks(self):
        if os.path.exists(self.storage_file):
            with open(self.storage_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []

    def _save_tasks(self):
        with open(self.storage_file, 'w', encoding='utf-8') as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=4)

    def add_task(self, title, description=""):
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "description": description,
            "status": "todo"
        }
        self.tasks.append(task)
        self._save_tasks()
        return task

    def list_tasks(self):
        return self.tasks

    def complete_task(self, task_id):
        for task in self.tasks:
            if task['id'] == task_id:
                task['status'] = 'done'
                self._save_tasks()
                return True
        return False

if __name__ == "__main__":
    manager = TaskManager()
    print("--- Task Manager ---")
    manager.add_task("Git Sandbox Setup", "Create repository structure and docs.")
    for t in manager.list_tasks():
        print(f"[{t['status']}] {t['id']}: {t['title']}")
