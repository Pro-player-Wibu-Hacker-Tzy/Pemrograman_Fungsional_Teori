# Pemrograman_Fungsional_Teori
# Pemrograman Fungsional – Tugas Teori 2

## Deskripsi Proyek

Proyek ini dibuat untuk memenuhi tugas mata kuliah **Pemrograman Fungsional**. Tujuan proyek adalah menerapkan konsep pemrograman fungsional melalui pembuatan sebuah library Python bernama `fplib.py` yang digunakan bersama oleh lima aplikasi dengan tema berbeda.

Library ini menyediakan fungsi-fungsi umum yang dapat digunakan kembali sehingga kode menjadi lebih modular, konsisten, dan mudah diuji.

## Struktur Proyek

```text
Pemrograman_Fungsional_Teori_GitHub/
│
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
├── HASIL_PENGUJIAN.txt
│
└── tugas_fp_t2/
    ├── fplib.py
    ├── kasir_kantin.py
    ├── presensi_kelas.py
    ├── perpustakaan_mini.py
    ├── keuangan_pribadi.py
    ├── nilai_mahasiswa.py
    ├── test_fplib.py
    └── test_aplikasi.py
```

## Library `fplib.py`

Library `fplib.py` berisi delapan fungsi umum yang digunakan oleh lima aplikasi.

| No. | Nama Fungsi | Kegunaan |
|---|---|---|
| 1 | `hitung_total()` | Menghitung total nilai data |
| 2 | `filter_data()` | Menyaring data berdasarkan kondisi |
| 3 | `cari_data()` | Mencari data berdasarkan kriteria |
| 4 | `urutkan_data()` | Mengurutkan data |
| 5 | `format_mata_uang()` | Memformat nilai menjadi mata uang |
| 6 | `hitung_persentase()` | Menghitung nilai persentase |
| 7 | `ekstrak_kolom()` | Mengambil nilai dari kolom tertentu |
| 8 | `kelompokkan_data()` | Mengelompokkan data berdasarkan kriteria |

## Lima Aplikasi

Proyek ini memiliki lima aplikasi dengan tema yang berbeda:

1. **Kasir Kantin** – Mengelola transaksi dan perhitungan belanja.
2. **Presensi Kelas** – Mengelola dan merangkum data kehadiran.
3. **Perpustakaan Mini** – Mengelola data dan ringkasan perpustakaan.
4. **Keuangan Pribadi** – Mengelola pemasukan dan pengeluaran.
5. **Nilai Mahasiswa** – Mengolah dan merangkum data nilai mahasiswa.

Setiap aplikasi menggunakan fungsi dari library `fplib.py` sesuai dengan kebutuhan pengolahan datanya.

## Konsep Pemrograman Fungsional

Penerapan konsep pemrograman fungsional dalam proyek ini meliputi:

- **Reusable functions:** fungsi umum dibuat dalam satu library agar dapat digunakan kembali.
- **Modularitas:** logika program dipisahkan ke dalam fungsi-fungsi yang memiliki tanggung jawab tertentu.
- **Higher-order functions:** penggunaan fungsi seperti `filter`, `map`, dan `sorted` pada pengolahan data sesuai kebutuhan.
- **Pengujian fungsi:** setiap fungsi library dan logika aplikasi diuji menggunakan `pytest`.

## Instalasi

Pastikan Python sudah terpasang di komputer.

1. Clone repository:

```bash
git clone URL_REPOSITORY_GITHUB
```

2. Masuk ke folder proyek:

```bash
cd Pemrograman_Fungsional_Teori_GitHub
```

3. Install dependensi:

```bash
python -m pip install -r requirements.txt
```

## Menjalankan Aplikasi

Masuk ke folder aplikasi:

```bash
cd tugas_fp_t2
```

Jalankan aplikasi yang diinginkan:

```bash
python kasir_kantin.py
python presensi_kelas.py
python perpustakaan_mini.py
python keuangan_pribadi.py
python nilai_mahasiswa.py
```

## Pengujian

Untuk menjalankan seluruh pengujian, gunakan perintah dari folder utama proyek:

```bash
python -m pytest tugas_fp_t2 -v
```

Pengujian mencakup fungsi-fungsi pada `fplib.py` dan logika dari aplikasi yang tersedia.

## Teknologi

- Python
- Pytest
- Git dan GitHub

**Mata Kuliah:** Pemrograman Fungsional  
**Tugas:** Teori 2