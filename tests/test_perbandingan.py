"""Skenario perbandingan BFS dan A* pada kondisi yang setara.

Skenario mengikuti proposal bagian 3.6: papan kosong, papan dengan
rintangan, perubahan posisi makanan, dan perubahan posisi tubuh ular.
Setiap kasus dijalankan beberapa kali agar data waktu lebih konsisten,
sesuai proposal.
"""

import pytest

from src.ai.astar import find_path as astar_find_path
from src.ai.bfs import find_path as bfs_find_path
from src.utils import metrics as metrics_module
from src.utils.metrics import record_search_metrics

BOARD_SIZE = (20, 20)
JUMLAH_PERCOBAAN = 3

DINDING = {(row, 10) for row in range(5, 15)}
TUBUH_PENDEK = {(10, 9), (10, 8), (10, 7)}
TUBUH_PANJANG = {
    (10, 9), (10, 8), (10, 7), (10, 6),
    (9, 8), (9, 7), (8, 7),
}

KASUS = [
    ("papan-kosong", (0, 0), (15, 17), set()),
    ("dengan-rintangan", (1, 1), (18, 18), DINDING),
    ("perubahan-makanan-dekat", (10, 10), (12, 12), set()),
    ("perubahan-makanan-jauh", (0, 0), (19, 19), set()),
    ("perubahan-tubuh-pendek", (10, 10), (5, 5), TUBUH_PENDEK),
    ("perubahan-tubuh-panjang", (10, 10), (5, 5), TUBUH_PANJANG),
]


@pytest.fixture(autouse=True)
def tabel_hasil_baru(tmp_path_factory, monkeypatch):
    """Arahkan CSV hasil ke file sementara agar data tim tidak tertimpa."""
    file_sementara = (
        tmp_path_factory.mktemp("hasil") / "hasil-perbandingan.csv"
    )
    monkeypatch.setattr(metrics_module, "HASIL_FILE", file_sementara)


def test_perbandingan_bfs_dan_astar():
    for nama, start, goal, blocked in KASUS:
        for percobaan in range(1, JUMLAH_PERCOBAAN + 1):
            hasil_bfs = bfs_find_path(start, goal, blocked, BOARD_SIZE)
            jalur_astar, metrik_astar = astar_find_path(
                start, goal, blocked, BOARD_SIZE
            )

            panjang_bfs = len(hasil_bfs["path"]) - 1 if hasil_bfs["path"] else 0
            panjang_astar = len(jalur_astar) - 1 if jalur_astar else 0

            assert hasil_bfs["success"] == metrik_astar["success"], nama

            if hasil_bfs["success"]:
                assert hasil_bfs["path"][0] == start, nama
                assert hasil_bfs["path"][-1] == goal, nama
                assert jalur_astar[0] == start, nama
                assert jalur_astar[-1] == goal, nama
                assert panjang_bfs == panjang_astar, nama

            record_search_metrics(
                hasil_bfs["elapsed_time"],
                hasil_bfs["explored_nodes"],
                panjang_bfs,
                hasil_bfs["success"],
                algorithm="BFS",
                scenario=nama,
                percobaan=percobaan,
            )
            record_search_metrics(
                metrik_astar["elapsed_time"],
                metrik_astar["explored_nodes"],
                panjang_astar,
                metrik_astar["success"],
                algorithm="A*",
                scenario=nama,
                percobaan=percobaan,
            )
