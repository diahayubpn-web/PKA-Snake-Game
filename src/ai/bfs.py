"""Implementasi algoritma Breadth-First Search (BFS) untuk Snake Pathfinder."""

from collections import deque
import time


def get_neighbors(pos, rows, cols):
    """Mengembalikan tetangga 4 arah (Atas, Bawah, Kiri, Kanan) di dalam grid."""
    r, c = pos
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    neighbors = []
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            neighbors.append((nr, nc))
    return neighbors


def reconstruct_path(came_from, start, goal):
    """Menyusun kembali rute dari start ke goal menggunakan dictionary parent."""
    path = []
    current = goal
    while current is not None:
        path.append(current)
        if current == start:
            break
        current = came_from.get(current)
    path.reverse()
    return path if path and path[0] == start else []


def find_path(start, goal, blocked, grid_size):
    """Mencari jalur terpendek menggunakan BFS (FIFO Queue)."""
    rows, cols = grid_size
    start_time = time.perf_counter()

    if start == goal:
        elapsed_ms = (time.perf_counter() - start_time) * 1000.0
        return {
            "path": [start],
            "explored_nodes": 1,
            "elapsed_time": elapsed_ms,
            "success": True,
        }

    if goal in blocked:
        elapsed_ms = (time.perf_counter() - start_time) * 1000.0
        return {
            "path": [],
            "explored_nodes": 0,
            "elapsed_time": elapsed_ms,
            "success": False,
        }

    frontier = deque([start])
    came_from = {start: None}
    explored_nodes = 0

    while frontier:
        current = frontier.popleft()
        explored_nodes += 1

        if current == goal:
            elapsed_ms = (time.perf_counter() - start_time) * 1000.0
            path = reconstruct_path(came_from, start, goal)
            return {
                "path": path,
                "explored_nodes": explored_nodes,
                "elapsed_time": elapsed_ms,
                "success": True,
            }

        for nxt in get_neighbors(current, rows, cols):
            if nxt in blocked or nxt in came_from:
                continue
            came_from[nxt] = current
            frontier.append(nxt)

    elapsed_ms = (time.perf_counter() - start_time) * 1000.0
    return {
        "path": [],
        "explored_nodes": explored_nodes,
        "elapsed_time": elapsed_ms,
        "success": False,
    }