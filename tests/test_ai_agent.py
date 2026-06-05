import unittest

from ai_agent import TowerState, TroopDeploymentAgent, UNIT_SPECS, generate_spawn_cells
from ai_evaluator import compare_agents


class TroopDeploymentAgentTest(unittest.TestCase):
    def test_spawn_cells_are_on_border(self):
        cells = generate_spawn_cells(rows=5, cols=5, border_width=1)
        self.assertIn((0, 0), cells)
        self.assertIn((4, 4), cells)
        self.assertNotIn((2, 2), cells)

    def test_choose_action_returns_affordable_valid_plan(self):
        agent = TroopDeploymentAgent(blocked_cells={(1, 1), (1, 2)})
        action = agent.choose_action(
            gold=200,
            towers=[TowerState(position=(3, 3), tower_type="normal", hp=1000)],
        )

        self.assertIsNotNone(action)
        self.assertLessEqual(UNIT_SPECS[action.unit_type]["cost"], 200)
        self.assertEqual(action.target_cell, (3, 3))
        self.assertGreater(action.path_length, 0)

    def test_choose_action_returns_none_without_budget(self):
        agent = TroopDeploymentAgent(blocked_cells=set())
        action = agent.choose_action(
            gold=50,
            towers=[TowerState(position=(3, 3), tower_type="normal", hp=1000)],
        )

        self.assertIsNone(action)

    def test_agent_uses_mixed_unit_composition(self):
        agent = TroopDeploymentAgent(blocked_cells=set())
        towers = [
            TowerState(position=(3, 3), tower_type="normal", hp=1000),
            TowerState(position=(7, 7), tower_type="evil", hp=2000),
            TowerState(position=(7, 11), tower_type="king", hp=3000),
        ]
        gold = 1000
        deployed = []

        while gold >= min(spec["cost"] for spec in UNIT_SPECS.values()) and len(deployed) < 5:
            action = agent.choose_action(gold, towers)
            self.assertIsNotNone(action)
            deployed.append(action.unit_type)
            gold -= UNIT_SPECS[action.unit_type]["cost"]
            agent.record_deployment(action)

        self.assertGreaterEqual(len(set(deployed)), 3)
        self.assertIn("golem", deployed)
        self.assertIn("crazy", deployed)

    def test_heuristic_agent_scores_above_random_baseline(self):
        result = compare_agents(blocked_cells={(1, 1), (1, 2), (2, 1)}, budget=1000)

        self.assertGreaterEqual(
            result["heuristic"]["score"],
            result["random_baseline"]["score"],
        )


if __name__ == "__main__":
    unittest.main()
