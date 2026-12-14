
import json

tasks = []


class CampusTasks:

    @staticmethod
    def add_task(title: str, due_date: str) -> str:
        if not title.strip():
            return "Task title cannot be empty."

        task = {
            "id": len(tasks) + 1,
            "title": title,
            "due_date": due_date,
            "completed": False
        }

        tasks.append(task)
        return json.dumps(task)

    @staticmethod
    def list_tasks() -> str:
        return json.dumps(tasks)

    @staticmethod
    def complete_task(task_id: int) -> str:
        for task in tasks:
            if task["id"] == task_id:
                task["completed"] = True
                return json.dumps(task)

        return "Task not found."
