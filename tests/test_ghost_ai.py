import io
from contextlib import redirect_stdout
import random
import unittest

from analyzer.ghost_ai import (
    CLYDE_SCATTER_CORNER,
    GRID_HEIGHT,
    GRID_WIDTH,
    SCATTER_CORNERS,
    GameState,
    analyze_all_ghosts,
    clyde_target,
    frightened_target,
    inky_target,
    main,
    pinky_target,
    scatter_target,
)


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

    def test_scatter_mode_corners(self) -> None:
        s = GameState(pacman_tile=(14, 23), pacman_dir="UP", blinky_tile=(12, 18), mode="SCATTER")
        self.assertEqual(analyze_all_ghosts(s), SCATTER_CORNERS)
        self.assertEqual(scatter_target("Blinky"), (25, 0))
        self.assertEqual(scatter_target("Pinky"), (2, 0))
        self.assertEqual(scatter_target("Inky"), (27, 34))
        self.assertEqual(scatter_target("Clyde"), (0, 34))

    def test_frightened_mode_within_grid_and_deterministic_with_rng(self) -> None:
        s = GameState(pacman_tile=(14, 23), pacman_dir="RIGHT", blinky_tile=(12, 18), mode="FRIGHTENED")
        res1 = analyze_all_ghosts(s, rng=random.Random(42))
        res2 = analyze_all_ghosts(s, rng=random.Random(42))
        self.assertEqual(res1, res2)
        for tile in res1.values():
            self.assertTrue(0 <= tile[0] < GRID_WIDTH)
            self.assertTrue(0 <= tile[1] < GRID_HEIGHT)
        single = frightened_target(random.Random(7))
        self.assertTrue(0 <= single[0] < GRID_WIDTH and 0 <= single[1] < GRID_HEIGHT)

    def test_cli_main_modes(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            main(["--mode", "SCATTER"])
        output = buf.getvalue()
        self.assertIn("Blinky: target=(25, 0)", output)
        self.assertIn("Clyde: target=(0, 34)", output)


if __name__ == "__main__":
    unittest.main()
