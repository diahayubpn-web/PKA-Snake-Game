# Panduan Kontribusi

Dokumen ini menjadi panduan kerja lima anggota kelompok dalam pengembangan Snake Game untuk mata kuliah Pengantar Kecerdasan Artifisial (PKA). Pembagian tanggung jawab di bawah mengikuti kesepakatan kelompok dan diselaraskan dengan `docs/pembagian-tugas.md`.

## 1. Anggota dan pembagian tanggung jawab

| Anggota | Tanggung jawab utama | Ruang lingkup pekerjaan |
|---|---|---|
| **Holland Imanuel P** | Sistem permainan inti | Representasi grid, posisi ular dan makanan, gerakan, pertumbuhan ular, serta aturan tabrakan |
| **Naisila Saputri** | Algoritma BFS | Implementasi BFS, rekonstruksi jalur, serta pencatatan jumlah node yang dieksplorasi dan waktu pencarian |
| **Dimas Torin Aryanto** | Algoritma A* | Implementasi A*, heuristik Manhattan, rekonstruksi jalur, serta pencatatan metrik pencarian |
| **Carenitha Khairunissa S** | Antarmuka dan mode permainan | Tampilan Pygame, kontrol manual, pemilihan mode Manual/BFS/A*, skor, dan tampilan status permainan |
| **Diah Ayu R.G** | Integrasi, pengujian, dan dokumentasi teknis | Menghubungkan modul, menyiapkan skenario pengujian, mengelola tabel hasil, serta membantu dokumentasi dan laporan |

### Batas tanggung jawab saat mengerjakan

- **Holland** menjadi penanggung jawab utama perubahan mekanik inti dan representasi kondisi permainan.
- **Naisila** menjadi penanggung jawab utama implementasi dan metrik pencarian BFS.
- **Dimas** menjadi penanggung jawab utama implementasi dan metrik pencarian A*.
- **Carenitha** menjadi penanggung jawab utama tampilan, input pemain, dan pergantian mode permainan.
- **Diah Ayu** mengoordinasikan integrasi antarmodul, pengujian skenario, rekap hasil, dan dokumentasi teknis.

Penanggung jawab utama bukan berarti anggota lain tidak boleh membantu. Semua anggota tetap perlu berkoordinasi sebelum mengubah kode atau format data yang digunakan bersama. Tanggung jawab integrasi dan pengujian juga merupakan kerja kelompok; Diah Ayu mengoordinasikannya.

## 2. Alur kerja Git dan GitHub

Agar pekerjaan tidak saling menimpa, gunakan alur berikut:

1. Pastikan perubahan terbaru dari branch `main` sudah diambil.
2. Buat branch untuk pekerjaan yang sedang dikerjakan.
3. Kerjakan perubahan pada file atau modul sesuai tanggung jawab.
4. Jalankan program atau pengujian yang relevan.
5. Commit perubahan dengan pesan yang jelas.
6. Push branch ke GitHub.
7. Buat Pull Request (PR) menuju `main`.
8. Minta anggota lain meninjau perubahan sebelum PR digabungkan.

Hindari mengerjakan fitur langsung pada branch `main`. Jangan menggabungkan PR tanpa pemeriksaan anggota lain.

### Contoh nama branch berdasarkan pekerjaan

| Anggota/pekerjaan | Contoh branch |
|---|---|
| Holland — sistem permainan inti | `feature/holland-game-core` |
| Naisila — BFS | `feature/naisila-bfs` |
| Dimas — A* | `feature/dimas-astar` |
| Carenitha — antarmuka dan mode | `feature/carenitha-ui-modes` |
| Diah Ayu — integrasi dan pengujian | `feature/diah-integrasi-testing` |

Nama branch dapat disesuaikan jika satu anggota mengerjakan beberapa tugas berbeda. Gunakan nama yang menjelaskan pekerjaan, bukan sekadar nama anggota.

### Contoh pesan commit

- `feat: add snake movement`
- `feat: implement BFS pathfinding`
- `feat: implement A* pathfinding`
- `feat: add manual and AI mode selection`
- `fix: prevent snake from crossing its body`
- `test: add BFS and A* scenarios`
- `docs: update technical documentation`

## 3. Koordinasi antarmodul

Struktur folder pada README merupakan struktur target yang dilengkapi secara bertahap. Penempatan file dapat disesuaikan dengan implementasi, tetapi tanggung jawab modul perlu dijaga.

| Modul | Penanggung jawab utama | Isi pekerjaan |
|---|---|---|
| Sistem permainan inti | Holland Imanuel P | Grid, ular, makanan, gerakan, pertumbuhan, dan tabrakan |
| Algoritma BFS | Naisila Saputri | Pencarian BFS, rekonstruksi jalur, jumlah node, dan waktu pencarian |
| Algoritma A* | Dimas Torin Aryanto | Pencarian A*, heuristik Manhattan, rekonstruksi jalur, dan metrik pencarian |
| Antarmuka Pygame | Carenitha Khairunissa S | Tampilan permainan, kontrol manual, pemilihan mode, skor, dan status |
| Integrasi, pengujian, dokumentasi | Diah Ayu R.G | Penghubung modul, skenario uji, tabel hasil, dan dokumentasi teknis |

Sebelum modul digabungkan, kelima anggota perlu menyepakati:
- Format koordinat grid, misalnya pasangan baris dan kolom.
- Format posisi ular, makanan, dan rintangan.
- Format jalur keluaran BFS dan A* agar dapat digunakan oleh sistem permainan.
- Cara modul AI menerima kondisi papan dan mengembalikan jalur.
- Definisi pengukuran waktu pencarian dan jumlah node yang dieksplorasi.

Jangan mengubah antarmuka atau format data antarmodul secara sepihak. Diskusikan perubahan dengan penanggung jawab modul terkait dan informasikan kepada kelompok.

## 4. Kesepakatan teknis proyek

Implementasi mengikuti proposal:

- Permainan memiliki tiga mode: Manual, AI BFS, dan AI A*.
- Mode manual dikendalikan menggunakan tombol panah.
- BFS menggunakan antrean (*queue*) untuk pencarian jalur.
- A* menggunakan fungsi biaya `f(n) = g(n) + h(n)` dengan heuristik Manhattan.
- Gerakan ular menggunakan empat arah: atas, bawah, kiri, dan kanan.
- Ular tidak boleh keluar dari batas papan atau menabrak tubuhnya sendiri maupun rintangan.
- Ketika makanan dimakan, ular bertambah panjang, skor bertambah, dan makanan baru ditempatkan pada sel kosong.
- Jalur AI harus diperiksa kembali berdasarkan kondisi papan terbaru sebelum gerakan dilakukan.
- Perbandingan BFS dan A* dilakukan pada kondisi awal dan skenario pengujian yang setara.

## 5. Standar penulisan kode

- Gunakan nama variabel, fungsi, dan file yang mudah dipahami.
- Buat fungsi dengan tanggung jawab yang jelas.
- Tambahkan komentar untuk logika yang tidak langsung mudah dipahami.
- Hindari duplikasi kode jika fungsi tersebut dapat digunakan bersama.
- Jangan mengunggah file sementara, cache, atau hasil build yang tidak diperlukan.
- Catat dependensi proyek pada `requirements.txt` setelah paket dan versinya disepakati kelompok.

## 6. Pengujian sebelum Pull Request

Sebelum membuat PR, pastikan:

- Program dapat dijalankan pada lingkungan pengembangan kelompok.
- Fitur yang diubah sudah diuji.
- Perubahan tidak merusak mode permainan lain.
- Deteksi tabrakan dan batas papan tetap berjalan.
- Perubahan BFS/A* diuji pada skenario yang relevan.
- Tidak ada perubahan milik anggota lain yang ikut terubah tanpa sengaja.

Pengujian BFS dan A* perlu menggunakan skenario yang setara, meliputi papan tanpa rintangan tambahan, papan dengan rintangan, posisi makanan yang berbeda, serta kondisi tubuh ular yang berubah atau bertambah panjang.

Diah Ayu mengoordinasikan penyusunan skenario dan rekap hasil. Setiap penanggung jawab modul tetap bertanggung jawab menguji implementasinya sendiri dan membantu analisis hasil.

## 7. Isi Pull Request

Setiap PR sebaiknya menjelaskan:

1. Tujuan perubahan.
2. Modul atau file yang diubah.
3. Cara menjalankan atau menguji perubahan.
4. Hasil pengujian.
5. Hal yang masih perlu diperhatikan anggota lain.

Gunakan judul PR yang spesifik, misalnya `Implement BFS pathfinding`, `Add A* pathfinding`, atau `Integrate game modes`.

## 8. Komunikasi dan tanggung jawab bersama

- Beri tahu kelompok sebelum mengubah file atau antarmuka yang digunakan bersama.
- Jika menemukan konflik Git, jangan langsung menghapus perubahan anggota lain.
- Jika pekerjaan terhambat, sampaikan status dan kendalanya kepada kelompok.
- Semua anggota wajib membantu integrasi, pengujian, dan pemeriksaan akhir.
- Jika ada perubahan pembagian tugas, sepakati bersama lalu perbarui `docs/pembagian-tugas.md` dan dokumen ini.

Panduan ini menjadi acuan kerja bersama agar setiap anggota memahami tanggung jawabnya dan seluruh modul dapat terintegrasi dengan baik.
