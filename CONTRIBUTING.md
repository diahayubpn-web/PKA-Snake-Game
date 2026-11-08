# Panduan Kontribusi

Dokumen ini menjadi panduan kerja bersama untuk pengembangan Snake Game pada mata kuliah Pengantar Kecerdasan Artifisial (PKA).

## 1. Alur kerja Git dan GitHub

Agar pekerjaan anggota tidak saling menimpa, gunakan alur berikut:

1. Pastikan perubahan terbaru sudah diambil dari branch `main`.
2. Buat branch baru untuk pekerjaan yang sedang dikerjakan.
3. Kerjakan dan uji perubahan pada branch tersebut.
4. Commit perubahan dengan pesan yang jelas.
5. Push branch ke GitHub.
6. Buat Pull Request (PR) menuju `main`.
7. Minta minimal satu anggota lain meninjau perubahan sebelum PR digabungkan.

Hindari mengerjakan fitur langsung pada branch `main`. Jangan menggabungkan PR sendiri tanpa pemeriksaan anggota lain, kecuali kelompok telah menyepakati aturan berbeda.

### Contoh nama branch

- `feature/game-core` — mekanik utama permainan
- `feature/bfs` — algoritma BFS
- `feature/astar` — algoritma A*
- `feature/manual-mode` — mode manual
- `fix/collision-check` — perbaikan deteksi tabrakan
- `docs/update-readme` — perubahan dokumentasi

### Contoh pesan commit

Gunakan awalan yang konsisten:

- `feat: add snake movement`
- `feat: implement BFS pathfinding`
- `feat: implement A* pathfinding`
- `fix: prevent snake from crossing wall`
- `test: add pathfinding test cases`
- `docs: update system design`

## 2. Pembagian file dan tanggung jawab

Struktur folder pada README merupakan struktur target yang akan dilengkapi secara bertahap. Sebelum membuat file baru, periksa struktur repository dan komunikasikan perubahan yang menyentuh bagian bersama.

| Bagian | Tanggung jawab utama |
|---|---|
| `src/game/` | Mekanik permainan, grid, ular, makanan, gerakan, skor, dan tabrakan |
| `src/ai/` | Algoritma BFS, A*, pencarian jalur, dan perhitungan metrik |
| `src/utils/` | Fungsi bantuan yang digunakan bersama |
| `assets/` | Gambar, suara, dan font |
| `tests/` | Pengujian fungsi dan skenario |
| `docs/` | Proposal, rancangan, pembagian tugas, dan catatan perkembangan |

Pembagian tugas anggota yang tertulis pada `docs/pembagian-tugas.md` masih berupa rancangan awal. Kelompok perlu menyepakatinya bersama sebelum dianggap sebagai pembagian final.

## 3. Kesepakatan teknis proyek

Implementasi harus mengikuti rancangan proposal:

- Permainan menyediakan tiga mode: Manual, AI BFS, dan AI A*.
- Mode manual dikendalikan menggunakan tombol panah.
- BFS menggunakan struktur antrean (*queue*) untuk pencarian jalur.
- A* menggunakan nilai biaya (f(n) = g(n) + h(n)), dengan heuristik Manhattan.
- Gerakan menggunakan empat arah: atas, bawah, kiri, dan kanan.
- Ular tidak boleh bergerak keluar batas papan atau menabrak tubuhnya sendiri maupun rintangan.
- Setelah ular memakan makanan, panjang ular dan skor bertambah, lalu makanan baru ditempatkan pada sel kosong.
- Jalur AI harus diperiksa kembali berdasarkan kondisi papan terbaru sebelum gerakan dilakukan.
- Perbandingan BFS dan A* harus menggunakan kondisi awal dan skenario pengujian yang setara.

### Data yang perlu disepakati bersama

Sebelum menghubungkan modul, sepakati format data yang digunakan, terutama:

- Representasi koordinat sel, misalnya pasangan baris dan kolom.
- Representasi posisi ular dan makanan.
- Representasi jalur hasil BFS/A*, termasuk urutan koordinat.
- Cara modul AI menerima kondisi papan dan mengembalikan jalur.
- Cara mencatat waktu pencarian, jumlah node yang dikunjungi, panjang jalur, dan keberhasilan.

Jangan mengubah format antarmodul secara sepihak. Diskusikan dahulu dengan anggota yang mengerjakan modul terkait.

## 4. Standar penulisan kode

- Gunakan nama variabel, fungsi, dan file yang mudah dipahami.
- Satu fungsi sebaiknya memiliki satu tanggung jawab yang jelas.
- Tambahkan komentar untuk logika yang tidak langsung mudah dipahami.
- Hindari menyalin kode yang sama ke beberapa tempat jika dapat dijadikan fungsi bersama.
- Jangan mengunggah file sementara, cache, atau hasil build yang tidak diperlukan.
- Catat dependensi proyek pada `requirements.txt` setelah versi dan paket disepakati kelompok.

## 5. Pengujian sebelum Pull Request

Sebelum membuat PR, periksa hal-hal berikut:

- Program dapat dijalankan pada lingkungan pengembangan kelompok.
- Fitur yang diubah sudah diuji.
- Perubahan tidak merusak mode permainan lain.
- Deteksi tabrakan dan batas papan tetap berjalan.
- Perubahan algoritma diuji pada skenario yang relevan.
- Tidak ada file atau perubahan milik anggota lain yang ikut terubah tanpa sengaja.

Untuk pengujian BFS dan A*, gunakan skenario yang setara, termasuk papan kosong, papan dengan rintangan, posisi makanan berbeda, serta kondisi tubuh ular yang berubah atau bertambah panjang.

## 6. Isi Pull Request

Setiap PR sebaiknya menjelaskan:

1. Tujuan perubahan.
2. File atau modul yang diubah.
3. Cara menjalankan atau menguji perubahan.
4. Hasil pengujian.
5. Hal yang masih perlu diperhatikan oleh anggota lain.

Gunakan judul PR yang spesifik, misalnya `Implement BFS pathfinding` atau `Add manual game controls`.

## 7. Komunikasi dan koordinasi

- Beri tahu kelompok sebelum mengubah file atau antarmuka yang digunakan bersama.
- Jika menemui konflik Git, jangan langsung menghapus perubahan anggota lain.
- Jika pekerjaan belum selesai, tuliskan status dan kendalanya pada catatan perkembangan.
- Semua anggota ikut membantu integrasi, pengujian, dan pemeriksaan akhir.
- Jika pembagian tugas berubah, perbarui `docs/pembagian-tugas.md` setelah disepakati.

Terima kasih sudah menjaga repository tetap rapi dan mudah dikerjakan bersama.
