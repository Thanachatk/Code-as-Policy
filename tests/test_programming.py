import unittest
from unittest.mock import patch

from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

from app.stages.programming import programming_stage


class ProgrammingStageTests(unittest.TestCase):
    def test_returns_code_from_model(self):
        prompts = []
        code = "app.standUp()\ntime.sleep(2)\ndrive(0.25, 0.0, 0.0, 1.2)"

        def generate(prompt):
            prompts.append(prompt.to_string())
            return AIMessage(content=code)

        with patch("app.stages.programming.llm", RunnableLambda(generate)):
            result = programming_stage({"user_request": "move forward 30 cm", "feedback": "Use the correct duration"})

        self.assertEqual(result, {"generated_code": code})
        self.assertIn("move forward 30 cm", prompts[0])
        self.assertIn("Output ONLY raw Python code", prompts[0])
        self.assertIn("Use the correct duration", prompts[0])


if __name__ == "__main__":
    unittest.main()
