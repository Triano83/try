"""Regression tests for the rebuilt source."""
from pacman_game.maze import generate_maze


def test_cached_distances_are_independent() -> None:
    """A caller cannot corrupt a cached distance map."""
    maze = generate_maze(15, 15, 42)
    first = maze.distances_from(0, 0)
    expected = first.copy()
    first.clear()
    assert maze.distances_from(0, 0) == expected
