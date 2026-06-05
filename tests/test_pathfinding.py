import unittest

from pathfinding import find_path, nearest_goal, neighbors


class PathfindingTest(unittest.TestCase):
    def test_neighbors_stay_inside_grid(self):
        self.assertEqual(set(neighbors((0, 0), rows=3, cols=3)), {(1, 0), (0, 1)})
        self.assertEqual(
            set(neighbors((1, 1), rows=3, cols=3)),
            {(0, 1), (2, 1), (1, 0), (1, 2)},
        )

    def test_nearest_goal_uses_manhattan_distance(self):
        self.assertEqual(nearest_goal((0, 0), [(5, 5), (1, 3), (3, 1)]), (1, 3))

    def test_find_path_avoids_blocked_cells(self):
        path = find_path(
            start=(0, 0),
            goals=[(2, 2)],
            blocked={(0, 1), (1, 1)},
            rows=3,
            cols=3,
        )

        self.assertEqual(path[0], (0, 0))
        self.assertEqual(path[-1], (2, 2))
        self.assertNotIn((0, 1), path)
        self.assertNotIn((1, 1), path)

    def test_find_path_returns_empty_when_unreachable(self):
        path = find_path(
            start=(0, 0),
            goals=[(2, 2)],
            blocked={(0, 1), (1, 0)},
            rows=3,
            cols=3,
        )

        self.assertEqual(path, [])

    def test_find_path_returns_empty_without_goals(self):
        self.assertEqual(find_path((0, 0), [], set(), rows=3, cols=3), [])


if __name__ == "__main__":
    unittest.main()
