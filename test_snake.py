import json
import os
import tempfile
import unittest
from snake import load_high_score, place_food, save_high_score, step


class SnakeTests(unittest.TestCase):
    def test_move_and_eat(self):
        moved, ate, alive = step([(1, 1), (0, 1)], (1, 0), (2, 1), 5, 5)
        self.assertEqual(moved, [(2, 1), (1, 1), (0, 1)])
        self.assertTrue(ate and alive)

    def test_wall_and_self_collision(self):
        self.assertFalse(step([(4, 1)], (1, 0), None, 5, 5)[2])
        self.assertFalse(step([(2, 2), (2, 1), (1, 1), (1, 2), (1, 3)], (-1, 0), None, 5, 5)[2])

    def test_tail_cell_is_available_when_not_growing(self):
        self.assertTrue(step([(1, 1), (1, 2), (2, 2), (2, 1)], (1, 0), None, 5, 5)[2])

    def test_high_score_persistence(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "score.json")
            self.assertEqual(load_high_score(path), 0)
            save_high_score(42, path)
            self.assertEqual(load_high_score(path), 42)
            with open(path, encoding="utf-8") as f:
                self.assertEqual(json.load(f)["high_score"], 42)

    def test_food_avoids_snake(self):
        self.assertNotIn(place_food([(0, 0)], 2, 2), [(0, 0)])


if __name__ == "__main__":
    unittest.main()
