"""Accurate Namco arcade Pac-Man Ghost AI chase-target equations.

Reproduces original arcade tile targeting for Blinky, Pinky (including the classic
UP-direction overflow bug where (+X, -4Y) also shifts -4 tiles left), Inky
(Blinky-to-(Pac-Man+2) vector doubling + same UP overflow bug), and Clyde
(Euclidean 8-tile scatter fallback).
"""

from dataclasses import dataclass
from math import dist
from typing import Literal

Direction = Literal["UP", "DOWN", "LEFT", "RIGHT"]
Tile = tuple[int, int]

DIR_VECTORS: dict[Direction, Tile] = {
    "UP": (0, -1),
    "DOWN": (0, 1),
    "LEFT": (-1, 0),
    "RIGHT": (1, 0),
}

CLYDE_SCATTER_CORNER: Tile = (0, 34)


@dataclass(frozen=True)
class GameState:
    pacman_tile: Tile
    pacman_dir: Direction
    blinky_tile: Tile
    clyde_tile: Tile = (12, 20)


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


def analyze_all_ghosts(state: GameState) -> dict[str, Tile]:
    return {
        "Blinky": blinky_target(state),
        "Pinky": pinky_target(state),
        "Inky": inky_target(state),
        "Clyde": clyde_target(state),
    }


def main() -> None:
    sample = GameState(pacman_tile=(14, 23), pacman_dir="UP", blinky_tile=(12, 18), clyde_tile=(10, 20))
    for ghost, target in analyze_all_ghosts(sample).items():
        print(f"{ghost}: target={target}")


if __name__ == "__main__":
    main()
