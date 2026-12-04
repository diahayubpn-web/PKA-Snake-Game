"""Implementasi algoritma A* (A-Star) dengan heuristik Manhattan Distance."""

import heapq
import time


def manhattan_distance(pos_a, pos_b):
    """Menghitung jarak heuristik Manhattan h(n) = |r1 - r2| + |c1 - c2|."""
    return abs(pos_a[0] - pos_b[0]) + abs(pos_a[1] - pos_b[1])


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
    """Menyusun kembali rute optimal dari start ke goal."""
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
    """Mencari jalur terpendek menggunakan A* berdasarkan f(n) = g(n) + h(n)."""
    rows, cols = grid_size
    start_time = time.perf_counter()

    if start == goal:
        elapsed_ms = (time.perf_counter() - start_time) * 1000.0
        return [start], {
            "explored_nodes": 1,
            "explored_order": [start],
            "explored_edges": [],
            "elapsed_time": elapsed_ms,
            "success": True,
        }

    if goal in blocked:
        elapsed_ms = (time.perf_counter() - start_time) * 1000.0
        return [], {
            "explored_nodes": 0,
            "explored_order": [],
            "explored_edges": [],
            "elapsed_time": elapsed_ms,
            "success": False,
        }

    open_heap = []
    initial_h = manhattan_distance(start, goal)
    counter = 0
    heapq.heappush(open_heap, (initial_h, initial_h, counter, start))

    came_from = {start: None}
    g_score = {start: 0}
    closed_set = set()
    explored_nodes = 0
    explored_order = []

    while open_heap:
        _, _, _, current = heapq.heappop(open_heap)

        if current in closed_set:
            continue

        closed_set.add(current)
        explored_nodes += 1
        explored_order.append(current)

        if current == goal:
            elapsed_ms = (time.perf_counter() - start_time) * 1000.0
            path = reconstruct_path(came_from, start, goal)
            return path, {
                "explored_nodes": explored_nodes,
                "explored_order": explored_order,
                "explored_edges": [
                    (came_from[node], node)
                    for node in explored_order
                    if came_from[node] is not None
                ],
                "elapsed_time": elapsed_ms,
                "success": True,
            }

        for nxt in get_neighbors(current, rows, cols):
            if nxt in blocked or nxt in closed_set:
                continue

            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(nxt, float("inf")):
                came_from[nxt] = current
                g_score[nxt] = tentative_g
                h_val = manhattan_distance(nxt, goal)
                f_val = tentative_g + h_val
                counter += 1
                heapq.heappush(open_heap, (f_val, h_val, counter, nxt))

    elapsed_ms = (time.perf_counter() - start_time) * 1000.0
    return [], {
        "explored_nodes": explored_nodes,
        "explored_order": explored_order,
        "explored_edges": [
            (came_from[node], node)
            for node in explored_order
            if came_from[node] is not None
        ],
        "elapsed_time": elapsed_ms,
        "success": False,
    }
