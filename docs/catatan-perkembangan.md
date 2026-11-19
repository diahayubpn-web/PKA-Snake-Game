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

## Hasil Pengujian Awal

Perbandingan pada grid 20 x 20 dengan empat skenario (`docs/hasil-pengujian/hasil-perbandingan.csv`):

| Skenario | Node BFS | Node A* | Hasil |
|---|---|---|---|
| papan-kosong | 377 | 33 | Jalur sama panjang (32 langkah), A* jauh lebih sedikit mengeksplorasi |
| dengan-rintangan | 386 | 35 | Jalur sama panjang (34 langkah) |
| tubuh-ular | 182 | 11 | Jalur sama panjang (10 langkah) |
| makanan-terkunci | 395 | 395 | Keduanya gagal karena tidak ada jalur |

## Catatan Keputusan Teknis

Keputusan berikut diterapkan pada implementasi saat ini (final setelah disepakati kelompok):

- Ukuran grid final: 20 x 20.
- Bahasa: Python; pustaka game: Pygame (2.6.1).
- Format koordinat: pasangan (baris, kolom).
- Kontrak fungsi AI: `find_path(start, goal, blocked_cells, board_size)`.
- Waktu diukur dengan `time.perf_counter()` dalam milidetik; node dieksplorasi dihitung saat node dikeluarkan dari antrean/heap.
- Hasil pengujian dicatat oleh `src/utils/metrics.py` ke file CSV di `docs/hasil-pengujian/`.

## Perbedaan Perilaku yang Perlu Disepakati

- BFS menolak start yang tercantum di `blocked_cells`, sedangkan A* mengizinkannya.
- BFS hanya menerima `board_size` berbentuk pasangan (baris, kolom), sedangkan A* juga menerima bilangan bulat (papan persegi).

Seragamkan atau sepakati bersama sebelum laporan akhir.
