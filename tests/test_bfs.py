"""Pengujian algoritma BFS pada grid Snake Game."""

from src.ai.bfs import find_path


def test_find_path_on_empty_square_board():
    result = find_path((0, 0), (2, 3), set(), (5, 5))

    assert result["path"][0] == (0, 0)
    assert result["path"][-1] == (2, 3)
    assert result["success"] is True
    assert len(result["path"]) - 1 == 5
    assert result["explored_nodes"] > 0
    assert result["elapsed_time"] >= 0


def test_find_path_avoids_blocked_cells():
    blocked = {(1, 0), (1, 1), (1, 2)}
    result = find_path((0, 0), (2, 0), blocked, (3, 4))

    assert result["path"] is not None
    assert result["path"][0] == (0, 0)
    assert result["path"][-1] == (2, 0)
    assert not any(position in blocked for position in result["path"])
    assert result["success"] is True


def test_find_path_returns_empty_when_goal_is_blocked():
    result = find_path((0, 0), (2, 2), {(2, 2)}, (3, 3))

    assert result["path"] == []
    assert result["success"] is False
    assert len(result["path"]) == 0


def test_find_path_returns_empty_when_no_route_exists():
    blocked = {(0, 1), (1, 0)}
    result = find_path((0, 0), (2, 2), blocked, (3, 3))

    assert result["path"] == []
    assert result["success"] is False


def test_start_equal_goal():
    result = find_path((1, 1), (1, 1), set(), (3, 3))

    assert result["path"] == [(1, 1)]
    assert result["success"] is True
    assert len(result["path"]) - 1 == 0


def test_start_is_allowed_even_if_listed_as_blocked():
    result = find_path((0, 0), (0, 2), {(0, 0)}, (3, 3))

    assert result["path"] == [(0, 0), (0, 1), (0, 2)]
    assert result["success"] is True
