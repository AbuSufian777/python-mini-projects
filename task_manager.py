PRIORITY_ORDER = {
    "high": 0,
    "medium": 1,
    "low": 2,
}


class TaskManager:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, title, priority="medium"):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("task title cannot be empty")

        if not isinstance(priority, str):
            raise ValueError("priority must be high, medium or low")

        clean_priority = priority.strip().lower()
        if clean_priority not in PRIORITY_ORDER:
            raise ValueError("priority must be high, medium or low")

        task = {
            "id": self.next_id,
            "title": title.strip(),
            "priority": clean_priority,
            "done": False,
        }
        self.tasks.append(task)
        self.next_id = self.next_id + 1
        return dict(task)

    def list_tasks(self, only_pending=False):
        if not isinstance(only_pending, bool):
            raise ValueError("only_pending must be True or False")
        tasks = self.tasks
        if only_pending:
            tasks = [task for task in tasks if not task["done"]]

        sorted_tasks = sorted(
            tasks,
            key=lambda task: (PRIORITY_ORDER[task["priority"]], task["id"]),
        )
        return [dict(task) for task in sorted_tasks]

    def complete_task(self, task_id):
        task = self._find_task(task_id)
        task["done"] = True
        return dict(task)

    def remove_task(self, task_id):
        task = self._find_task(task_id)
        self.tasks.remove(task)
        return dict(task)

    def _find_task(self, task_id):
        if isinstance(task_id, bool) or not isinstance(task_id, int):
            raise ValueError("task not found: " + str(task_id))
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        raise ValueError("task not found: " + str(task_id))


def main():
    manager = TaskManager()
    manager.add_task("Revise counting problems", "high")
    manager.add_task("Practice C pointers", "medium")
    manager.add_task("Clean notebook notes", "low")

    print("Tasks by priority:")
    for task in manager.list_tasks():
        status = "done" if task["done"] else "pending"
        print(task["id"], "-", task["title"], "-", task["priority"], "-", status)

    manager.complete_task(1)
    print("Pending tasks:")
    for task in manager.list_tasks(only_pending=True):
        print(task["id"], "-", task["title"])


if __name__ == "__main__":
    main()
