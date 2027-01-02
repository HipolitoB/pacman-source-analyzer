"""Accurate Namco arcade Pac-Man Ghost AI chase-target equations.

Reproduces original arcade tile targeting for Blinky, Pinky (including the classic
UP-direction overflow bug where (+X, -4Y) also shifts -4 tiles left), Inky
(Blinky-to-(Pac-Man+2) vector doubling + same UP overflow bug), and Clyde
(Euclidean 8-tile scatter fallback), plus Scatter corners and Frightened mode.
"""

import argparse
from dataclasses import dataclass
from math import dist
import random
from typing import Literal

Direction = Literal["UP", "DOWN", "LEFT", "RIGHT"]
Mode = Literal["CHASE", "SCATTER", "FRIGHTENED"]
Tile = tuple[int, int]

GRID_WIDTH = 28
GRID_HEIGHT = 36

DIR_VECTORS: dict[Direction, Tile] = {
    "UP": (0, -1),
    "DOWN": (0, 1),
    "LEFT": (-1, 0),
    "RIGHT": (1, 0),
}

CLYDE_SCATTER_CORNER: Tile = (0, 34)

SCATTER_CORNERS: dict[str, Tile] = {
    "Blinky": (25, 0),
    "Pinky": (2, 0),
    "Inky": (27, 34),
    "Clyde": CLYDE_SCATTER_CORNER,
}


@dataclass(frozen=True)
class GameState:
    pacman_tile: Tile
    pacman_dir: Direction
    blinky_tile: Tile
    clyde_tile: Tile = (12, 20)
    mode: Mode = "CHASE"


def _offset_with_up_bug(tile: Tile, direction: Direction, tiles_ahead: int) -> Tile:
    dx, dy = DIR_VECTORS[direction]
    x, y = tile[0] + dx * tiles_ahead, tile[1] + dy * tiles_ahead
    # Classic arcade assembly overflow bug when moving UP shifts X left by tiles_ahead too
    if direction == "UP":
        x -= tiles_ahead
    return (x, y)


def blinky_target(state: GameState) -> Tile:
    """Blinky directly targets Pac-Man's current tile."""
    return state.pacman_tile


def pinky_target(state: GameState) -> Tile:
    """Pinky targets 4 tiles ahead of Pac-Man (with UP overflow bug)."""
    return _offset_with_up_bug(state.pacman_tile, state.pacman_dir, 4)


def inky_target(state: GameState) -> Tile:
    """Inky doubles the vector from Blinky to 2 tiles ahead of Pac-Man."""
    pivot = _offset_with_up_bug(state.pacman_tile, state.pacman_dir, 2)
    vx = pivot[0] - state.blinky_tile[0]
    vy = pivot[1] - state.blinky_tile[1]
    return (pivot[0] + vx, pivot[1] + vy)


def clyde_target(state: GameState, scatter_corner: Tile = CLYDE_SCATTER_CORNER) -> Tile:
    """Clyde chases Pac-Man beyond 8 tiles, else retreats to scatter corner."""
    if dist(state.clyde_tile, state.pacman_tile) >= 8.0:
        return state.pacman_tile
    return scatter_corner


def scatter_target(ghost: str) -> Tile:
    """Return the fixed arcade scatter-mode corner tile for a ghost."""
    if ghost not in SCATTER_CORNERS:
        raise ValueError(f"Unknown ghost: {ghost!r}")
    return SCATTER_CORNERS[ghost]


def frightened_target(rng: random.Random | None = None) -> Tile:
    """Return a pseudo-random flee tile on the 28x36 arcade grid."""
    generator = rng if rng is not None else random
    return (generator.randrange(GRID_WIDTH), generator.randrange(GRID_HEIGHT))


def analyze_all_ghosts(
    state: GameState,
    mode: Mode | None = None,
    rng: random.Random | None = None,
) -> dict[str, Tile]:
    """Compute target tiles for all four ghosts in CHASE, SCATTER, or FRIGHTENED mode."""
    active_mode = mode if mode is not None else state.mode
    if active_mode == "CHASE":
        return {
            "Blinky": blinky_target(state),
            "Pinky": pinky_target(state),
            "Inky": inky_target(state),
            "Clyde": clyde_target(state),
        }
    if active_mode == "SCATTER":
        return {ghost: scatter_target(ghost) for ghost in ("Blinky", "Pinky", "Inky", "Clyde")}
    if active_mode == "FRIGHTENED":
        generator = rng if rng is not None else random
        return {
            ghost: frightened_target(generator)
            for ghost in ("Blinky", "Pinky", "Inky", "Clyde")
        }
    raise ValueError(f"Unsupported mode: {active_mode!r}")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Pac-Man Ghost AI target tile analyzer")
    parser.add_argument("--px", type=int, default=14, help="Pac-Man X tile (0-27)")
    parser.add_argument("--py", type=int, default=23, help="Pac-Man Y tile (0-35)")
    parser.add_argument("--dir", choices=("UP", "DOWN", "LEFT", "RIGHT"), default="UP", help="Pac-Man direction")
    parser.add_argument("--bx", type=int, default=12, help="Blinky X tile (0-27)")
    parser.add_argument("--by", type=int, default=18, help="Blinky Y tile (0-35)")
    parser.add_argument("--cx", type=int, default=10, help="Clyde X tile (0-27)")
    parser.add_argument("--cy", type=int, default=20, help="Clyde Y tile (0-35)")
    parser.add_argument("--mode", choices=("CHASE", "SCATTER", "FRIGHTENED"), default="CHASE", help="Ghost AI mode")
    parser.add_argument("--seed", type=int, default=None, help="Optional RNG seed for FRIGHTENED mode")
    args = parser.parse_args(argv)

    sample = GameState(
        pacman_tile=(args.px, args.py),
        pacman_dir=args.dir,
        blinky_tile=(args.bx, args.by),
        clyde_tile=(args.cx, args.cy),
        mode=args.mode,
    )
    rng = random.Random(args.seed) if args.seed is not None else None
    for ghost, target in analyze_all_ghosts(sample, rng=rng).items():
        print(f"{ghost}: target={target}")


if __name__ == "__main__":
    main()
