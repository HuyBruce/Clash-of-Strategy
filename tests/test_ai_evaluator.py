import unittest

from ai_evaluator import compare_agents, serializable_result, summarize_comparison


class AiEvaluatorTest(unittest.TestCase):
    def test_compare_agents_respects_budget_and_step_limit(self):
        result = compare_agents(blocked_cells=set(), budget=500, max_steps=3)

        self.assertLessEqual(result["heuristic"]["deployments"], 3)
        self.assertLessEqual(result["random_baseline"]["deployments"], 3)
        self.assertGreaterEqual(result["heuristic"]["remaining_gold"], 0)
        self.assertGreaterEqual(result["random_baseline"]["remaining_gold"], 0)

    def test_summary_reports_heuristic_lift(self):
        result = compare_agents(blocked_cells={(1, 1), (1, 2), (2, 1)}, budget=1000)
        summary = summarize_comparison(result)

        self.assertIn("score_lift_pct", summary)
        self.assertGreaterEqual(summary["score_lift_pct"], 0)
        self.assertGreaterEqual(
            result["heuristic"]["captured_value"],
            result["random_baseline"]["captured_value"],
        )

    def test_serializable_result_keeps_plan_details(self):
        result = compare_agents(blocked_cells=set(), budget=300, max_steps=1)
        payload = serializable_result(result)

        self.assertIn("summary", payload)
        self.assertIn("plan", payload["heuristic"])
        self.assertIsInstance(payload["heuristic"]["plan"], list)
        if payload["heuristic"]["plan"]:
            action = payload["heuristic"]["plan"][0]
            self.assertIn("unit_type", action)
            self.assertIn("spawn_cell", action)
            self.assertIn("target_cell", action)


if __name__ == "__main__":
    unittest.main()
