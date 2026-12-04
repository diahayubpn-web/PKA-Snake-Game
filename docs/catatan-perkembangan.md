# Catatan Perkembangan Proyek

Dokumen ini digunakan untuk mencatat perkembangan nyata proyek Snake Game. Perbarui catatan setiap kali ada pekerjaan atau keputusan penting.

## Informasi Proyek

- Mata kuliah: Pengantar Kecerdasan Artifisial
- Proyek: Snake Game
- Algoritma: BFS dan A*
- Mode permainan: Manual, AI BFS, AI A*
- Metode pengembangan: Game Development Life Cycle (GDLC)

## Status Pengerjaan

| Tahapan | Status | Catatan |
|---|---|---|
| Penyusunan proposal | Selesai | Proposal di Google Docs, tautan di `docs/proposal/README.md` |
| Perancangan sistem | Selesai | `docs/perancangan/rancangan-sistem.md` |
| Pembuatan game dasar | Selesai | Menu, mode manual, skor, game over di `src/ui/game_ui.py` |
| Implementasi BFS | Selesai | `src/ai/bfs.py` |
| Implementasi A* | Selesai | `src/ai/astar.py` dengan heuristik Manhattan |
| Integrasi tiga mode | Selesai | `game_ui.py` memanggil `find_path` BFS/A* dengan rintangan dan tubuh ular sebagai penghalang |
| Pengujian | Berjalan | 16 tes lulus (A*, BFS, perbandingan); hasil awal di `docs/hasil-pengujian/` |
| Laporan akhir dan presentasi | Belum dimulai | Analisis tabel perbandingan menjadi bahan laporan |

## Log Pengerjaan

| Tanggal | Anggota | Pekerjaan / keputusan |
|---|---|---|
| 08 Nov | Diah | Struktur repo awal, pembagian file, kontrak fungsi AI (`find_path`), README |
| 09 Nov | Dimas | Implementasi A* + heuristik Manhattan + unit test A* |
| 09 Nov | Naisila | Implementasi BFS, integrasi BFS/A* dengan rintangan ke game |
| 09 Nov | Carenitha | Tampilan menu dan mode permainan |
| 09 Nov | Diah | Merge cabang anggota ke `feature/integration-testing` |
| 19 Nov | Diah | Merge `main` dan `feature/bfs`; menambah tes BFS, tes perbandingan, pencatat metrik (`metrics.py`), `main.py`, dan tabel hasil CSV |
| 19 Nov | Diah | BFS disamakan dengan A*: posisi start di `blocked_cells` diizinkan (atas kesepakatan Naisila) |
| 19 Nov | Diah | Skenario perbandingan disesuaikan dengan proposal bagian 3.6 (4 skenario) dan setiap kasus diulang 3 kali |

## Hasil Pengujian Awal

Perbandingan pada grid 20 x 20, setiap kasus diulang 3 kali lalu dirata-rata (`docs/hasil-pengujian/hasil-perbandingan.csv`). Skenario mengikuti proposal bagian 3.6.

| Skenario | Waktu BFS (ms) | Waktu A* (ms) | Node BFS | Node A* | Hasil |
|---|---|---|---|---|---|
| papan-kosong | 1,62 | 0,25 | 377 | 33 | Berhasil, jalur 32 langkah |
| dengan-rintangan | 1,65 | 0,38 | 386 | 35 | Berhasil, jalur 34 langkah |
| perubahan-makanan-dekat | 0,26 | 0,05 | 37 | 5 | Berhasil, jalur 4 langkah |
| perubahan-makanan-jauh | 1,75 | 0,33 | 400 | 39 | Berhasil, jalur 38 langkah |
| perubahan-tubuh-pendek | 0,70 | 0,08 | 186 | 11 | Berhasil, jalur 10 langkah |
| perubahan-tubuh-panjang | 0,75 | 0,10 | 178 | 11 | Berhasil, jalur 10 langkah |

Pola hasil: jalur yang ditemukan selalu sama panjang, tetapi A* mengeksplorasi jauh lebih sedikit node pada seluruh skenario yang berhasil.

## Catatan Keputusan Teknis

Keputusan berikut diterapkan pada implementasi saat ini (final setelah disepakati kelompok):

- Ukuran grid final: 20 x 20.
- Bahasa: Python; pustaka game: Pygame (2.6.1).
- Format koordinat: pasangan (baris, kolom).
- Kontrak fungsi AI: `find_path(start, goal, blocked_cells, board_size)`.
- Waktu diukur dengan `time.perf_counter()` dalam milidetik; node dieksplorasi dihitung saat node dikeluarkan dari antrean/heap.
- Hasil pengujian dicatat oleh `src/utils/metrics.py` ke file CSV di `docs/hasil-pengujian/`.

## Perbedaan Perilaku yang Perlu Disepakati

- BFS hanya menerima `board_size` berbentuk pasangan (baris, kolom), sedangkan A* juga menerima bilangan bulat (papan persegi).

Seragamkan atau sepakati bersama sebelum laporan akhir.
