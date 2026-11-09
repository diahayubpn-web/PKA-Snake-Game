"""Algoritma A* dengan heuristik Manhattan untuk pencarian jalur pada grid."""

from heapq import heappop, heappush
from itertools import count
from time import perf_counter


def manhattan_distance(position, goal):
    """Menghitung jarak Manhattan antara dua koordinat (baris, kolom).

    Heuristik ini sesuai untuk grid dengan gerakan empat arah dan biaya
    setiap langkah yang sama.
    """
    row_distance = abs(position[0] - goal[0])
    column_distance = abs(position[1] - goal[1])
    return row_distance + column_distance


def _normalize_board_size(board_size):
    """Mengubah ukuran papan menjadi pasangan (jumlah_baris, jumlah_kolom)."""
    if isinstance(board_size, int):
        rows, columns = board_size, board_size
    else:
        try:
            rows, columns = board_size
        except (TypeError, ValueError):
            raise ValueError(
                "board_size harus berupa bilangan bulat atau pasangan (baris, kolom)."
            ) from None

    if (
        not isinstance(rows, int)
        or isinstance(rows, bool)
        or not isinstance(columns, int)
        or isinstance(columns, bool)
        or rows <= 0
        or columns <= 0
    ):
        raise ValueError("Ukuran baris dan kolom harus berupa bilangan bulat positif.")

    return rows, columns


def _normalize_position(position, name):
    """Memastikan koordinat memiliki format (baris, kolom)."""
    try:
        row, column = position
    except (TypeError, ValueError):
        raise ValueError(f"{name} harus berupa pasangan (baris, kolom).") from None

    if (
        not isinstance(row, int)
        or isinstance(row, bool)
        or not isinstance(column, int)
        or isinstance(column, bool)
    ):
        raise ValueError(f"Koordinat {name} harus berupa bilangan bulat.")

    return row, column


def _is_inside_board(position, rows, columns):
    """Memeriksa apakah koordinat berada di dalam batas papan."""
    row, column = position
    return 0 <= row < rows and 0 <= column < columns


def _reconstruct_path(came_from, current):
    """Menyusun jalur dari posisi awal sampai posisi tujuan."""
    path = [current]

    while current in came_from:
        current = came_from[current]
        path.append(current)

    path.reverse()
    return path


def find_path(start, goal, blocked_cells, board_size):
    """Mencari jalur terpendek menggunakan algoritma A*.

    Args:
        start: Koordinat awal dalam format (baris, kolom).
        goal: Koordinat tujuan dalam format (baris, kolom).
        blocked_cells: Kumpulan/list koordinat yang tidak boleh dilewati.
        board_size: Ukuran papan berbentuk integer (grid persegi) atau
            pasangan (jumlah_baris, jumlah_kolom).

    Returns:
        tuple: (path, metrics).
            path adalah list koordinat dari start sampai goal, termasuk
            kedua titik tersebut. Jika jalur tidak ditemukan, path bernilai None.
            metrics berisi elapsed_time (milidetik), explored_nodes,
            path_length (jumlah langkah), dan success.

    Catatan:
        Gerakan hanya diizinkan ke atas, bawah, kiri, dan kanan. Setiap
        gerakan memiliki biaya 1. Posisi start tetap diizinkan meskipun
        tercantum dalam blocked_cells, karena posisi tersebut ditempati
        kepala ular saat pencarian dimulai.
    """
    start_time = perf_counter()

    rows, columns = _normalize_board_size(board_size)
    start = _normalize_position(start, "start")
    goal = _normalize_position(goal, "goal")

    if not _is_inside_board(start, rows, columns):
        raise ValueError("Koordinat start berada di luar batas papan.")
    if not _is_inside_board(goal, rows, columns):
        raise ValueError("Koordinat goal berada di luar batas papan.")

    blocked = {
        _normalize_position(cell, "blocked_cells")
        for cell in blocked_cells
    }
    blocked.discard(start)

    explored_nodes = 0

    def build_result(path):
        elapsed_time = (perf_counter() - start_time) * 1000
        metrics = {
            "elapsed_time": elapsed_time,
            "explored_nodes": explored_nodes,
            "path_length": len(path) - 1 if path is not None else 0,
            "success": path is not None,
        }
        return path, metrics

    if start == goal:
        return build_result([start])

    if goal in blocked:
        return build_result(None)

    # Elemen heap: (f_score, h_score, urutan, posisi, g_score).
    # Counter mencegah heap membandingkan koordinat saat prioritas sama.
    open_set = []
    sequence = count()
    start_h = manhattan_distance(start, goal)
    heappush(open_set, (start_h, start_h, next(sequence), start, 0))

    came_from = {}
    g_score = {start: 0}

    # Urutan tetangga dibuat konsisten agar hasil pengujian deterministik.
    directions = (
        (-1, 0),  # atas
        (1, 0),   # bawah
        (0, -1),  # kiri
        (0, 1),   # kanan
    )

    while open_set:
        _, _, _, current, current_g = heappop(open_set)

        # Lewati entri lama jika posisi tersebut sudah memiliki g_score
        # yang lebih baik.
        if current_g != g_score.get(current):
            continue

        explored_nodes += 1

        if current == goal:
            return build_result(_reconstruct_path(came_from, current))

        current_row, current_column = current

        for row_step, column_step in directions:
            neighbor = (
                current_row + row_step,
                current_column + column_step,
            )

            if not _is_inside_board(neighbor, rows, columns):
                continue
            if neighbor in blocked:
                continue

            tentative_g = current_g + 1

            if tentative_g >= g_score.get(neighbor, float("inf")):
                continue

            came_from[neighbor] = current
            g_score[neighbor] = tentative_g
            heuristic = manhattan_distance(neighbor, goal)
            f_score = tentative_g + heuristic

            heappush(
                open_set,
                (
                    f_score,
                    heuristic,
                    next(sequence),
                    neighbor,
                    tentative_g,
                ),
            )

    return build_result(None)
