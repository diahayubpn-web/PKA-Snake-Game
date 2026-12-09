# Pembagian Tugas Kelompok

Dokumen ini memuat pembagian tanggung jawab anggota dalam pengembangan Snake Game untuk mata kuliah Pengantar Kecerdasan Artifisial (PKA).

## Identitas Kelompok

| No. | Nama | NIM |
|---|---|---|
| 1 | Naisila Saputri | 11251006 |
| 2 | Diah Ayu Regno Gufarra | 11251034 |
| 3 | Dimas Torin Aryanto | 11251036 |
| 4 | Carenitha Khairunissa S | 11251046 |
| 5 | Holland Imanuel P | 11251062 |

## Pembagian Tanggung Jawab

| Anggota | Fokus utama | Branch GitHub | Hasil pekerjaan |
|---|---|---|---|
| Holland Imanuel P | Sistem permainan inti | `feature/game-core` | Representasi grid, posisi ular dan makanan, gerakan, pertumbuhan ular, serta aturan tabrakan |
| Naisila Saputri | Algoritma BFS | `feature/bfs` | Implementasi BFS, rekonstruksi jalur, dan pencatatan jumlah node yang dieksplorasi serta waktu pencarian |
| Dimas Torin Aryanto | Algoritma A* | `feature/astar` | Implementasi A*, heuristik Manhattan, rekonstruksi jalur, dan pencatatan metrik pencarian |
| Carenitha Khairunissa S | Antarmuka dan mode permainan | `feature/game-interface` | Tampilan Pygame, kontrol manual, pemilihan mode Manual/BFS/A*, skor, dan tampilan status permainan |
| Diah Ayu R.G | Integrasi, pengujian, dan dokumentasi teknis | `feature/integration-testing` | Menghubungkan modul, menyiapkan skenario pengujian, mengelola tabel hasil, serta membantu dokumentasi dan laporan |

## Tanggung Jawab Bersama

Semua anggota tetap bertanggung jawab untuk:
- Memahami alur program dan rancangan sistem secara keseluruhan.
- Mengikuti aturan gerak ular dan representasi grid yang telah disepakati.
- Menguji perubahan sebelum digabungkan ke branch utama.
- Memberikan ulasan terhadap pekerjaan anggota lain.
- Mencatat kendala, keputusan, dan perkembangan pekerjaan.
- Membantu integrasi dan perbaikan bug, bukan hanya mengerjakan modul sendiri.

## Ketentuan Integrasi

1. Modul BFS dan A* harus menerima representasi papan, posisi kepala ular, posisi makanan, dan informasi kotak yang terhalang dengan format yang sama.
2. Kedua algoritma harus menghasilkan format jalur yang sama agar dapat digunakan oleh sistem permainan.
3. Sistem permainan bertanggung jawab memeriksa ulang keamanan langkah sebelum ular bergerak.
4. Pengukuran waktu pencarian dan jumlah node harus menggunakan definisi yang konsisten untuk BFS dan A*.
5. Perubahan antarmuka atau aturan permainan harus dikomunikasikan kepada anggota yang mengerjakan modul terkait.

## Catatan

Pembagian ini menjadi acuan koordinasi pengerjaan. Jika ada perubahan tanggung jawab, perbarui dokumen ini setelah disepakati bersama oleh kelompok.
