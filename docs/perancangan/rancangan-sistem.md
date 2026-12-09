# Rancangan Sistem Snake Game

## 1. Gambaran Umum

Game dikembangkan dengan tiga mode:
- **Manual:** pemain mengendalikan ular melalui tombol arah keyboard.
- **AI BFS:** ular mencari jalur menuju makanan menggunakan Breadth-First Search.
- **AI A*:** ular mencari jalur menuju makanan menggunakan A* dan heuristik Manhattan.

Mode otomatis menjalankan pencarian dari posisi kepala ular menuju posisi makanan. Jalur harus mempertimbangkan batas papan dan kotak yang sedang ditempati tubuh ular.

## 2. Lingkungan Permainan

- Papan direpresentasikan sebagai grid.
- Ukuran awal yang direncanakan adalah 20 × 20 kotak.
- Koordinat menggunakan pasangan (baris, kolom).
- Objek utama: kepala ular, tubuh ular, makanan, dan batas papan.
- Rintangan tambahan dapat digunakan pada skenario pengujian sesuai rancangan proposal.
- Hanya ada satu makanan pada satu waktu. Setelah dimakan, makanan baru ditempatkan pada kotak kosong yang valid.

Ukuran grid dan detail tampilan dapat disesuaikan ketika implementasi dimulai, tetapi konfigurasi yang digunakan untuk membandingkan BFS dan A* harus sama.

## 3. Komponen Sistem

| Komponen | Tanggung jawab |
|---|---|
| Game Board | Menyimpan ukuran grid dan keadaan setiap kotak |
| Snake | Menyimpan posisi kepala dan tubuh serta mengatur gerakan dan pertumbuhan |
| Food | Menempatkan makanan pada posisi kosong |
| Collision | Memeriksa tabrakan dengan dinding, tubuh ular, dan rintangan jika digunakan |
| BFS | Mencari jalur menggunakan antrian (queue) |
| A* | Mencari jalur menggunakan antrian prioritas dan fungsi evaluasi |
| Game Controller | Mengatur mode, alur permainan, dan pemanggilan algoritma |
| Metrics | Mencatat waktu pencarian, node dieksplorasi, panjang jalur, dan keberhasilan |

Nama dan pemisahan modul dapat disesuaikan saat struktur kode disepakati.

## 4. Representasi Search Problem

- **Initial state:** posisi kepala ular.
- **Actions:** bergerak satu kotak ke atas, bawah, kiri, atau kanan.
- **Transition model:** menentukan posisi berikutnya berdasarkan aksi.
- **Goal state:** posisi makanan.
- **Path cost:** jumlah langkah yang ditempuh; setiap gerakan memiliki biaya yang sama.
- **Constraints:** posisi di luar grid, tubuh ular, dan rintangan tidak boleh dilalui berdasarkan aturan permainan.

## 5. Algoritma BFS

BFS menggunakan queue untuk memeriksa node berdasarkan tingkat jarak dari posisi awal. Setiap node yang ditemukan perlu ditandai agar tidak diproses berulang, dan informasi node sebelumnya disimpan untuk menyusun kembali jalur.

Pada grid dengan biaya setiap langkah yang seragam, BFS menemukan jalur dengan jumlah langkah minimum jika jalur tersedia. BFS tidak menggunakan heuristik.

## 6. Algoritma A*

A* memilih node berdasarkan nilai evaluasi:

`f(n) = g(n) + h(n)`

Keterangan:
- `g(n)`: biaya dari posisi awal ke node saat ini.
- `h(n)`: perkiraan biaya dari node saat ini ke tujuan.
- `f(n)`: jumlah biaya aktual dan perkiraan biaya.

Heuristik yang direncanakan adalah Manhattan:

`h(n) = |r_n - r_t| + |c_n - c_t|`

dengan (r_n, c_n) sebagai koordinat node dan (r_t, c_t) sebagai koordinat tujuan. A* menggunakan priority queue untuk memilih node dengan nilai evaluasi terendah.

## 7. Alur Mode Otomatis

1. Baca posisi kepala, tubuh ular, makanan, dan rintangan.
2. Bentuk informasi kotak yang dapat atau tidak dapat dilalui.
3. Jalankan algoritma yang dipilih (BFS atau A*).
4. Jika jalur ditemukan, ambil langkah berikutnya dari jalur.
5. Periksa kembali apakah langkah tersebut aman berdasarkan kondisi permainan terbaru.
6. Gerakkan ular dan perbarui posisi tubuh serta skor.
7. Jika makanan dimakan, tempatkan makanan baru pada kotak kosong.
8. Lakukan pencarian ulang berdasarkan keadaan terbaru.
9. Jika jalur tidak ditemukan, tangani kondisi tersebut tanpa melakukan gerakan yang melanggar aturan.

**Penting:** posisi tubuh ular berubah setiap kali bergerak. Karena itu, jalur yang ditemukan sebelumnya tidak boleh dianggap selalu aman. Sistem harus memperbarui keadaan dan memvalidasi langkah sebelum gerakan dilakukan.

## 8. Skenario Pengujian

| Skenario | Kondisi yang diuji | Tujuan |
|---|---|---|
| Papan kosong | Tidak ada rintangan tambahan | Mengamati pencarian pada kondisi sederhana |
| Papan dengan rintangan | Beberapa kotak diblokir | Mengamati pengaruh rintangan terhadap pencarian |
| Perubahan posisi makanan | Tujuan berada di beberapa posisi, dekat maupun jauh | Mengamati pengaruh lokasi tujuan |
| Perubahan posisi tubuh ular | Tubuh ular bertambah panjang dan ruang gerak berubah | Menguji pembaruan keadaan dan keamanan jalur |

Untuk perbandingan yang adil, BFS dan A* diuji dengan ukuran grid, posisi awal, posisi makanan, susunan rintangan, dan kondisi tubuh ular yang setara.

## 9. Parameter Evaluasi

| Parameter | Definisi |
|---|---|
| Waktu pencarian | Durasi dari mulai pencarian sampai jalur ditemukan atau dinyatakan tidak tersedia, dalam milidetik |
| Node dieksplorasi | Jumlah node yang diperiksa selama pencarian |
| Panjang jalur | Jumlah langkah dari posisi awal menuju makanan |
| Tingkat keberhasilan | Persentase percobaan ketika ular mencapai makanan tanpa tabrakan |

Tingkat keberhasilan:

`(jumlah percobaan berhasil / jumlah seluruh percobaan) × 100%`

Hasil pengukuran diisi setelah implementasi dan pengujian dilakukan. Jangan memasukkan angka perkiraan sebagai hasil eksperimen.
