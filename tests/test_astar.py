"""Pengujian algoritma A* pada grid Snake Game."""

from src.ai.astar import find_path, manhattan_distance


def test_manhattan_distance():
    assert manhattan_distance((0, 0), (3, 4)) == 7
    assert manhattan_distance((5, 2), (1, 2)) == 4


def test_find_path_on_empty_square_board():
    path, metrics = find_path((0, 0), (2, 3), set(), (5, 5))

    assert path[0] == (0, 0)
    assert path[-1] == (2, 3)
    assert len(path) - 1 == 5
    assert metrics["success"] is True
    assert metrics["explored_nodes"] > 0
    assert metrics["elapsed_time"] >= 0


def test_find_path_avoids_blocked_cells():
    blocked = {(1, 0), (1, 1), (1, 2)}
    path, metrics = find_path((0, 0), (2, 0), blocked, (3, 4))

    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (2, 0)
    assert not any(position in blocked for position in path)
    assert metrics["success"] is True


def test_find_path_returns_empty_when_goal_is_blocked():
    path, metrics = find_path((0, 0), (2, 2), {(2, 2)}, (3, 3))

    assert path == []
    assert metrics["success"] is False
    assert len(path) == 0


def test_find_path_returns_empty_when_no_route_exists():
    blocked = {(0, 1), (1, 0)}
    path, metrics = find_path((0, 0), (2, 2), blocked, (3, 3))

    assert path == []
    assert metrics["success"] is False


def test_start_equal_goal():
    path, metrics = find_path((1, 1), (1, 1), set(), (3, 3))

    assert path == [(1, 1)]
    assert metrics["success"] is True
    assert len(path) - 1 == 0


def test_start_is_allowed_even_if_listed_as_blocked():
    path, metrics = find_path((0, 0), (0, 2), {(0, 0)}, (3, 3))

    assert path == [(0, 0), (0, 1), (0, 2)]
    assert metrics["success"] is True


def test_goal_outside_board_returns_empty_path():
    """Goal di luar papan: tidak ada jalur, tanpa exception.

    Catatan: versi lama melempar ValueError untuk koordinat di luar
    papan. Versi baru tidak memvalidasi input, jadi perilaku untuk
    start di luar papan perlu dikonfirmasi ke tim.
    """
    path, metrics = find_path((0, 0), (3, 1), set(), (3, 3))

    assert path == []
    assert metrics["success"] is False
