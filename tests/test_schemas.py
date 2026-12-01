import unittest

from pydantic import ValidationError

from app.schemas import RobotTask, TaskPlan


class RobotTaskTests(unittest.TestCase):
    def test_valid_tasks_and_empty_plan(self):
        for task in (
            {"action": "move", "direction": "forward", "distance": 0.5},
            {"action": "rotate", "direction": "left", "angle": 90},
            {"action": "stop"},
        ):
            with self.subTest(task=task):
                RobotTask.model_validate(task)
        self.assertEqual(TaskPlan(task=[]).task, [])

    def test_invalid_parameters_are_rejected(self):
        for task in (
            {"action": "move", "direction": "left"},
            {"action": "move", "direction": "forward", "distance": 1.1},
            {"action": "rotate", "direction": "right", "angle": 181},
            {"action": "rotate", "direction": "right", "angle": 90, "distance": 0.5},
            {"action": "stop", "distance": 1},
            {"action": "stop", "unexpected": True},
        ):
            with self.subTest(task=task), self.assertRaises(ValidationError):
                RobotTask.model_validate(task)


if __name__ == "__main__":
    unittest.main()
