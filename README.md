# Snake Game Berbasis Kecerdasan Artifisial

**Tugas Besar Pengantar Kecerdasan Artifisial (PKA)**  
**Topik:** Pengembangan Snake Game Berbasis Kecerdasan Artifisial Menggunakan Algoritma BFS dan A* untuk Pencarian Jalur Otomatis.

Repository ini digunakan untuk menyimpan source code, dokumentasi perancangan, hasil pengujian, dan laporan pengembangan proyek Snake Game.

## Deskripsi Proyek

Proyek ini mengembangkan Snake Game dengan tiga mode permainan:

1. **Manual** — pemain mengendalikan ular menggunakan tombol arah pada keyboard.
2. **AI BFS** — ular mencari jalur menuju makanan menggunakan Breadth-First Search (BFS).
3. **AI A*** — ular mencari jalur menuju makanan menggunakan algoritma A* dengan heuristik Manhattan.

BFS dan A* akan dibandingkan pada kondisi papan dan aturan permainan yang setara. Perbandingan dilakukan berdasarkan waktu pencarian, jumlah node yang dieksplorasi, panjang jalur, dan keberhasilan mencapai makanan tanpa tabrakan.

## Tujuan

- Mengembangkan Snake Game dengan mode manual dan otomatis.
- Menerapkan BFS dan A* untuk pencarian jalur pada papan berbentuk grid.
- Memastikan jalur dan langkah ular diperiksa terhadap dinding serta tubuh ular.
- Membandingkan kinerja BFS dan A* menggunakan skenario pengujian yang konsisten.
- Mendokumentasikan proses pengembangan dan hasil evaluasi.

## Teknologi dan Konsep

| Komponen | Rencana penggunaan |
|---|---|
| Bahasa pemrograman | Python (sesuaikan dengan keputusan implementasi kelompok) |
| Pustaka game | Pygame (jika digunakan dalam implementasi) |
| Representasi lingkungan | Grid 20 × 20 sebagai rancangan awal |
| Algoritma pertama | Breadth-First Search (BFS) |
| Algoritma kedua | A* dengan heuristik Manhattan |
| Metode pengembangan | Game Development Life Cycle (GDLC) |

> Ukuran grid 20 × 20 merupakan rancangan awal dan dapat disesuaikan. Detail perangkat dan pustaka mengikuti keputusan implementasi akhir kelompok.

## Struktur Repository

```text
PKA-Snake-Game/
├── README.md
├── CONTRIBUTING.md
├── requirements.txt
├── .gitignore
├── docs/
│   ├── proposal/
│   ├── perancangan/
│   │   └── rancangan-sistem.md
│   ├── pembagian-tugas.md
│   └── catatan-perkembangan.md
├── src/
│   ├── main.py
│   ├── game/
│   │   ├── board.py
│   │   ├── snake.py
│   │   └── food.py
│   ├── ai/
│   │   ├── bfs.py
│   │   └── astar.py
│   ├── ui/
│   │   └── game_ui.py
│   └── utils/
│       └── metrics.py
├── assets/
│   ├── images/
│   ├── sounds/
│   └── fonts/
└── tests/
```

Berkas modul di dalam `src/` saat ini merupakan kerangka awal. Implementasi fitur akan dikerjakan sesuai pembagian tugas kelompok.

## Anggota Kelompok

| No. | Nama | NIM |
|---|---|---|
| 1 | Naisila Saputri | 11251006 |
| 2 | Diah Ayu Regno Gufarra | 11251034 |
| 3 | Dimas Torin Aryanto | 11251036 |
| 4 | Carenitha Khairunissa S | 11251046 |
| 5 | Holland Imanuel P | 11251062 |

Pembagian tanggung jawab teknis dijelaskan pada [docs/pembagian-tugas.md](docs/pembagian-tugas.md).

## Dokumentasi

- Proposal: `docs/proposal/`
- Rancangan sistem dan algoritma: [docs/perancangan/rancangan-sistem.md](docs/perancangan/rancangan-sistem.md)
- Pembagian tugas: [docs/pembagian-tugas.md](docs/pembagian-tugas.md)
- Catatan perkembangan: [docs/catatan-perkembangan.md](docs/catatan-perkembangan.md)

## Parameter Evaluasi

| Parameter | Keterangan |
|---|---|
| Waktu pencarian | Waktu sejak algoritma mulai mencari hingga jalur ditemukan/tidak tersedia (ms) |
| Node dieksplorasi | Jumlah node yang diperiksa selama pencarian |
| Panjang jalur | Jumlah langkah dari kepala ular ke makanan |
| Keberhasilan | Apakah ular mencapai makanan tanpa tabrakan |

Tingkat keberhasilan dihitung dengan rumus:

`(jumlah percobaan berhasil / jumlah seluruh percobaan) × 100%`

## Tahapan Pengembangan

Proyek direncanakan mengikuti GDLC: Initiation, Pre-production, Production, Testing, dan Release. Jadwal rinci dan perkembangan aktual dicatat di folder `docs/`.

## Status Proyek

- [x] Proposal proyek disusun.
- [x] Perancangan sistem dan algoritma difinalisasi.
- [x] Fitur dasar Snake Game dibuat.
- [x] BFS dan A* diimplementasikan.
- [x] Mode manual, AI BFS, dan AI A* diintegrasikan.
- [x] Pengujian dan perbandingan algoritma dilakukan.
- [ ] Laporan akhir dan presentasi disiapkan.

---

Dikembangkan untuk tugas besar mata kuliah Pengantar Kecerdasan Artifisial, Program Studi Informatika, Institut Teknologi Kalimantan.
