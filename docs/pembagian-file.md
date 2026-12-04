# Pembagian File Pengerjaan

Setiap anggota mengerjakan file sesuai job desk. Jangan mengubah file anggota lain tanpa diskusi.

| Anggota | File yang dikerjakan | Fokus |
|---|---|---|
| Holland Imanuel P | `src/game/board.py`, `src/game/snake.py`, `src/game/food.py` | Grid/papan, gerak dan pertumbuhan ular, makanan, serta tabrakan |
| Naisila Saputri | `src/ai/bfs.py` | BFS, rekonstruksi jalur, jumlah node, dan waktu pencarian |
| Dimas Torin Aryanto | `src/ai/astar.py` | A*, heuristik Manhattan, rekonstruksi jalur, dan metrik pencarian |
| Carenitha Khairunissa S | `src/ui/game_ui.py` | Tampilan Pygame, kontrol manual, pilihan mode, skor, dan status |
| Diah Ayu R.G | `src/main.py`, `src/utils/metrics.py`, `tests/`, `docs/catatan-perkembangan.md` | Integrasi, pengujian, rekap hasil, dan dokumentasi teknis |

## Kesepakatan fungsi AI

BFS dan A* memakai bentuk fungsi yang sama:

`find_path(start, goal, blocked_cells, board_size)`

- `start` dan `goal`: koordinat `(x, y)`.
- `blocked_cells`: kumpulan koordinat yang tidak boleh dilewati.
- `board_size`: ukuran papan.
- Kedua fungsi harus mengembalikan format hasil yang sama, berisi jalur dan metrik pencarian (waktu dan jumlah node).

Jika implementasi membutuhkan perubahan kontrak fungsi, sepakati bersama sebelum mengubah file.

## Aturan singkat

1. Kerjakan di branch masing-masing, bukan langsung di `main`.
2. Jangan mengedit file PIC lain tanpa diskusi.
3. Uji perubahan, lalu buat Pull Request ke `main`.
