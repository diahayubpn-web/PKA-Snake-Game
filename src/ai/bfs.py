
"""Algoritma Breadth-First Search untuk pencarian jalur."""

from collections import deque
from time import perf_counter


def find_path(start, goal, blocked_cells, board_size):
    """
    Mencari jalur terpendek menggunakan algoritma BFS.

    Parameter:
    - start: posisi awal ular (baris, kolom)
    - goal: posisi makanan (baris, kolom)
    - blocked_cells: kumpulan posisi yang tidak boleh dilewati
    - board_size: ukuran papan dalam bentuk (jumlah_baris, jumlah_kolom)

    Mengembalikan:
    - path: jalur dari posisi awal sampai tujuan
    - elapsed_time: waktu pencarian dalam milidetik
    - explored_nodes: jumlah node yang diperiksa
    - path_length: jumlah langkah pada jalur
    - success: status apakah jalur ditemukan
    """

    start_time = perf_counter()

    rows, cols = board_size
    blocked = set(blocked_cells)

    # Posisi start tetap diizinkan meskipun tercantum di blocked_cells,
    # karena posisi tersebut ditempati kepala ular saat pencarian dimulai.
    blocked.discard(start)

    # Empat arah gerakan: atas, bawah, kiri, kanan
    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    # Memeriksa apakah posisi berada di dalam papan
    def is_valid(position):
        row, col = position

        return (
            0 <= row < rows
            and 0 <= col < cols
            and position not in blocked
        )

    # Kondisi awal tidak valid
    if not is_valid(start) or not is_valid(goal):
        elapsed_time = (perf_counter() - start_time) * 1000

        return {
            "path": None,
            "elapsed_time": elapsed_time,
            "explored_nodes": 0,
            "path_length": 0,
            "success": False
        }

    # Antrean BFS dimulai dari posisi awal
    queue = deque([start])

    # Menyimpan posisi yang sudah dikunjungi
    visited = {start}

    # Menyimpan asal setiap posisi untuk membentuk kembali jalur
    parent = {start: None}

    explored_nodes = 0
    found = False

    # Proses pencarian BFS
    while queue:
        current = queue.popleft()
        explored_nodes += 1

        # Tujuan berhasil ditemukan
        if current == goal:
            found = True
            break

        row, col = current

        # Memeriksa empat posisi tetangga
        for dr, dc in directions:
            neighbor = (row + dr, col + dc)

            if is_valid(neighbor) and neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    # Membentuk kembali jalur dari tujuan ke awal
    path = None

    if found:
        path = []
        current = goal

        while current is not None:
            path.append(current)
            current = parent[current]

        path.reverse()

    # Menghitung waktu dan panjang jalur
    elapsed_time = (perf_counter() - start_time) * 1000
    path_length = len(path) - 1 if path else 0

    return {
        "path": path,
        "elapsed_time": elapsed_time,
        "explored_nodes": explored_nodes,
        "path_length": path_length,
        "success": found
    }
