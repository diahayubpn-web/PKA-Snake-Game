"""Skenario perbandingan BFS dan A* pada kondisi yang setara.

Setiap skenario dijalankan pada kedua algoritma dengan papan, posisi
awal, posisi makanan, dan rintangan yang sama. Hasil dicatat ke tabel
CSV melalui record_search_metrics untuk bahan laporan.
"""

import pytest

from src.ai.astar import find_path as astar_find_path
from src.ai.bfs import find_path as bfs_find_path
from src.utils.metrics import HASIL_FILE, record_search_metrics

BOARD_SIZE = (20, 20)

SKENARIO = {
    "papan-kosong": {
        "start": (0, 0),
        "goal": (15, 17),
        "blocked": set(),
    },
    "dengan-rintangan": {
        "start": (1, 1),
        "goal": (18, 18),
        "blocked": {(row, 10) for row in range(5, 15)},
    },
    "tubuh-ular": {
        "start": (10, 10),
        "goal": (5, 5),
        "blocked": {(10, 9), (10, 8), (10, 7), (10, 6), (9, 8)},
    },
    "makanan-terkunci": {
        "start": (0, 0),
        "goal": (10, 10),
        "blocked": {(9, 10), (11, 10), (10, 9), (10, 11)},
    },
}


@pytest.fixture(scope="module", autouse=True)
def tabel_hasil_baru():
    HASIL_FILE.unlink(missing_ok=True)


def test_perbandingan_bfs_dan_astar():
    for nama, kasus in SKENARIO.items():
        hasil_bfs = bfs_find_path(
            kasus["start"], kasus["goal"], kasus["blocked"], BOARD_SIZE
        )
        jalur_astar, metrik_astar = astar_find_path(
            kasus["start"], kasus["goal"], kasus["blocked"], BOARD_SIZE
        )

        assert hasil_bfs["success"] == metrik_astar["success"], nama

        if hasil_bfs["success"]:
            assert hasil_bfs["path"][0] == kasus["start"], nama
            assert hasil_bfs["path"][-1] == kasus["goal"], nama
            assert jalur_astar[0] == kasus["start"], nama
            assert jalur_astar[-1] == kasus["goal"], nama
            assert hasil_bfs["path_length"] == metrik_astar["path_length"], nama

        record_search_metrics(
            hasil_bfs["elapsed_time"],
            hasil_bfs["explored_nodes"],
            hasil_bfs["path_length"],
            hasil_bfs["success"],
            algorithm="BFS",
            scenario=nama,
        )
        record_search_metrics(
            metrik_astar["elapsed_time"],
            metrik_astar["explored_nodes"],
            metrik_astar["path_length"],
            metrik_astar["success"],
            algorithm="A*",
            scenario=nama,
        )
