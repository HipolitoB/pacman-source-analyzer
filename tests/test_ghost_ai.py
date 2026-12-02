import unittest

from analyzer.ghost_ai import CLYDE_SCATTER_CORNER, GameState, analyze_all_ghosts, clyde_target, inky_target, pinky_target


class TestGhostAI(unittest.TestCase):
    def test_pinky_up_direction_overflow_bug(self) -> None:
        s = GameState(pacman_tile=(14, 23), pacman_dir="UP", blinky_tile=(12, 20))
        self.assertEqual(pinky_target(s), (10, 19))

    def test_inky_vector_doubling(self) -> None:
        s = GameState(pacman_tile=(14, 20), pacman_dir="RIGHT", blinky_tile=(12, 20))
        # Pivot is (16, 20); Blinky->Pivot is (+4, 0); target = (20, 20)
        self.assertEqual(inky_target(s), (20, 20))

    def test_clyde_eight_tile_scatter_threshold(self) -> None:
        far = GameState(pacman_tile=(20, 20), pacman_dir="LEFT", blinky_tile=(1, 1), clyde_tile=(10, 20))
        near = GameState(pacman_tile=(14, 20), pacman_dir="LEFT", blinky_tile=(1, 1), clyde_tile=(10, 20))
        self.assertEqual(clyde_target(far), (20, 20))
        self.assertEqual(clyde_target(near), CLYDE_SCATTER_CORNER)

    def test_analyze_all_ghosts_keys(self) -> None:
        s = GameState(pacman_tile=(14, 23), pacman_dir="LEFT", blinky_tile=(12, 18))
        res = analyze_all_ghosts(s)
        self.assertEqual(set(res.keys()), {"Blinky", "Pinky", "Inky", "Clyde"})


if __name__ == "__main__":
    unittest.main()
