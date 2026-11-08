# Pembagian Tugas Kelompok

Dokumen ini membagi pekerjaan pengembangan Snake Game sesuai proposal proyek. Pembagian berikut merupakan rancangan awal dan dapat disepakati ulang oleh seluruh anggota.

## Identitas Kelompok

| No. | Nama | NIM |
|---|---|---|
| 1 | Naisila Saputri | 11251006 |
| 2 | Diah Ayu Regno Gufarra | 11251034 |
| 3 | Dimas Torin Aryanto | 11251036 |
| 4 | Carenitha Khairunissa S | 11251046 |
| 5 | Holland Imanuel P | 11251062 |

## Pembagian Tanggung Jawab

| Anggota | Fokus utama | Hasil pekerjaan |
|---|---|---|
| Naisila Saputri | Sistem permainan inti | Representasi grid, posisi ular dan makanan, gerakan, pertumbuhan ular, serta aturan tabrakan |
| Diah Ayu Regno Gufarra | Algoritma BFS | Implementasi BFS, rekonstruksi jalur, dan pencatatan jumlah node yang dieksplorasi serta waktu pencarian |
| Dimas Torin Aryanto | Algoritma A* | Implementasi A*, heuristik Manhattan, rekonstruksi jalur, dan pencatatan metrik pencarian |
| Carenitha Khairunissa S | Antarmuka dan mode permainan | Tampilan Pygame, kontrol manual, pemilihan mode Manual/BFS/A*, skor, dan tampilan status permainan |
| Holland Imanuel P | Integrasi, pengujian, dan dokumentasi teknis | Menghubungkan modul, menyiapkan skenario pengujian, mengelola tabel hasil, serta membantu dokumentasi dan laporan |

## Tanggung Jawab Bersama

Semua anggota wajib:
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
4. Pengukuran waktu dan node harus dilakukan dengan definisi yang konsisten untuk BFS dan A*.
5. Perubahan antarmuka atau aturan permainan harus dikomunikasikan kepada anggota yang mengerjakan algoritma.

## Catatan

Pembagian ini adalah usulan berdasarkan kebutuhan pada proposal, bukan penetapan sepihak. Pastikan semua anggota menyetujui pembagian dan dapat bertukar bantuan ketika diperlukan.
