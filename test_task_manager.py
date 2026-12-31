import unittest

from task_manager import TaskManager


class TestTaskManager(unittest.TestCase):
    def test_add_and_list_by_priority(self):
        manager = TaskManager()
        manager.add_task("Clean notes", "low")
        manager.add_task("Revise math", "high")
        manager.add_task("Practice C", "medium")

        titles = [task["title"] for task in manager.list_tasks()]
        self.assertEqual(titles, ["Revise math", "Practice C", "Clean notes"])

    def test_same_priority_keeps_order(self):
        manager = TaskManager()
        manager.add_task("First", "high")
        manager.add_task("Second", "high")

        titles = [task["title"] for task in manager.list_tasks()]
        self.assertEqual(titles, ["First", "Second"])

    def test_complete_task(self):
        manager = TaskManager()
        task = manager.add_task("Revise math", "high")
        manager.add_task("Practice C", "low")

        done = manager.complete_task(task["id"])
        self.assertTrue(done["done"])

        pending = manager.list_tasks(only_pending=True)
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0]["title"], "Practice C")

    def test_remove_task(self):
        manager = TaskManager()
        task = manager.add_task("Revise math")
        manager.add_task("Practice C")

        removed = manager.remove_task(task["id"])
        self.assertEqual(removed["title"], "Revise math")
        self.assertEqual(len(manager.list_tasks()), 1)

    def test_invalid_input(self):
        manager = TaskManager()
        with self.assertRaises(ValueError):
            manager.add_task("   ")
        with self.assertRaises(ValueError):
            manager.add_task("Study", "urgent")
        with self.assertRaises(ValueError):
            manager.complete_task(999)
        with self.assertRaises(ValueError):
            manager.remove_task(999)

    def test_only_pending_must_be_bool(self):
        manager = TaskManager()
        with self.assertRaises(ValueError):
            manager.list_tasks(only_pending="yes")

    def test_bool_and_float_ids_do_not_match_first_task(self):
        manager = TaskManager()
        manager.add_task("Revise math")
        with self.assertRaises(ValueError):
            manager.complete_task(True)
        with self.assertRaises(ValueError):
            manager.remove_task(1.0)
        self.assertFalse(manager.list_tasks()[0]["done"])

    def test_add_returns_copy(self):
        manager = TaskManager()
        task = manager.add_task('Revise math', 'high')
        task['title'] = 'Changed'
        task['done'] = True
        saved = manager.list_tasks()[0]
        self.assertEqual(saved['title'], 'Revise math')
        self.assertFalse(saved['done'])

    def test_list_returns_copy(self):
        manager = TaskManager()
        manager.add_task("Revise math", "high")
        tasks = manager.list_tasks()
        tasks[0]["title"] = "Changed"
        self.assertEqual(manager.list_tasks()[0]["title"], "Revise math")


if __name__ == "__main__":
    unittest.main()
