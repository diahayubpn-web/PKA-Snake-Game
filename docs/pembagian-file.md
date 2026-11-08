# Pembagian File Pengerjaan

Setiap anggota mengerjakan file sesuai job desk. Jangan mengubah file anggota lain tanpa diskusi.

| Anggota | File yang dikerjakan | Fokus |
|---|---|---|
| Holland Imanuel P | `src/game/board.py`, `src/game/snake.py`, `src/game/food.py` | Grid/papan, posisi dan gerak ular, pertumbuhan, makanan, serta aturan tabrakan |
| Naisila Saputri | `src/ai/bfs.py` | Algoritma BFS, rekonstruksi jalur, jumlah node, dan waktu pencarian |
| Dimas Torin Aryanto | `src/ai/astar.py` | Algoritma A*, heuristik Manhattan, rekonstruksi jalur, dan metrik pencarian |
| Carenitha Khairunissa S | `src/ui/game_ui.py` | Tampilan Pygame, kontrol manual, pilihan mode, skor, dan status permainan |
| Diah Ayu R.G | `src/main.py`, `src/utils/metrics.py`, `tests/`, `docs/catatan-perkembangan.md` | Integrasi modul, pengujian, rekap hasil, dan dokumentasi teknis |

## Kontrak modul AI

Agar BFS dan A* mudah dipakai oleh modul game, keduanya menggunakan fungsi:

`find_path(start, goal, blocked_cells, width, height)`

- `start` dan `goal`: koordinat `(x, y)`.
- `blocked_cells`: kumpulan koordinat yang tidak boleh dilewati.
- `width` dan `height`: ukuran papan.
- Hasil: dictionary berisi `path`, `nodes_explored`, dan `search_time_ms`.

Kedua algoritma harus memakai format hasil yang sama. Jalur perlu diperiksa kembali oleh sistem permainan sebelum ular bergerak.

## Aturan kerja

1. Kerjakan file pada branch masing-masing.
2. Jangan mengubah `main` secara langsung.
3. Jika perlu mengubah format data atau fungsi bersama, diskusikan dahulu.
4. Uji perubahan sebelum membuat Pull Request ke `main`.
