import unittest
from unittest.mock import patch

from langchain_core.runnables import RunnableLambda

from app.stages.qa import QAResult, QA_stage


class QAStageTests(unittest.TestCase):
    def test_passes_generated_code_and_returns_report(self):
        prompts = []

        def review(prompt):
            prompts.append(prompt.to_string())
            return QAResult(qa_status="rejected", qa_report="Review complete")

        with patch("app.stages.qa.llm") as model:
            model.with_structured_output.return_value = RunnableLambda(review)
            result = QA_stage({"user_request": "stop", "generated_code": "app.move(0.0, 0.0, 0.0)"})

        model.with_structured_output.assert_called_once_with(QAResult)

        self.assertIn("app.move(0.0, 0.0, 0.0)", prompts[0])
        self.assertIn("Original user request:\nstop", prompts[0])
        self.assertIn("Hard limits: |vx| <= 0.40", prompts[0])
        self.assertIn("Do not ask for a repository", prompts[0])
        self.assertIn('"rejected" if there is an issue or you cannot verify', prompts[0])
        self.assertEqual(result, {"qa_status": "rejected", "qa_report": "Review complete"})


if __name__ == "__main__":
    unittest.main()
