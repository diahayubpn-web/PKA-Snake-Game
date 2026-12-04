"""Pengukuran metrik pencarian algoritma."""

import csv
from pathlib import Path

HASIL_DIR = Path(__file__).resolve().parents[2] / "docs" / "hasil-pengujian"
HASIL_FILE = HASIL_DIR / "hasil-perbandingan.csv"

KOLOM = [
    "algoritma",
    "skenario",
    "percobaan",
    "waktu_pencarian_ms",
    "node_dieksplorasi",
    "panjang_jalur",
    "berhasil",
]


def record_search_metrics(
    elapsed_time,
    explored_nodes,
    path_length,
    success,
    algorithm="",
    scenario="",
    percobaan="",
):
    """Simpan satu baris hasil pencarian ke tabel CSV perbandingan.

    Parameter ``algorithm``, ``scenario``, dan ``percobaan`` opsional
    agar tanda tangan awal tetap kompatibel. File dan header dibuat
    otomatis pada pemanggilan pertama.
    """
    HASIL_DIR.mkdir(parents=True, exist_ok=True)

    is_new = not HASIL_FILE.exists()

    with open(HASIL_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if is_new:
            writer.writerow(KOLOM)

        writer.writerow(
            [
                algorithm,
                scenario,
                percobaan,
                round(elapsed_time, 3),
                explored_nodes,
                path_length,
                success,
            ]
        )
