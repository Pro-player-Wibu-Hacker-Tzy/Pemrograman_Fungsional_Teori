"""Pengujian logika inti lima aplikasi."""
import pytest
from kasir_kantin import buat_ringkasan_kasir
from presensi_kelas import buat_rekap_presensi
from perpustakaan_mini import buat_ringkasan_perpustakaan
from keuangan_pribadi import buat_ringkasan_keuangan
from nilai_mahasiswa import buat_rekap_nilai


def test_kasir_menghitung_total_dengan_jumlah():
    menu = [{"nama": "Roti", "harga": 5000, "stok": 5}]
    keranjang = [{"nama": "Roti", "jumlah": 2}]
    hasil = buat_ringkasan_kasir(menu, keranjang)
    assert hasil["total"] == 10000


def test_kasir_menolak_jumlah_melebihi_stok():
    menu = [{"nama": "Roti", "harga": 5000, "stok": 1}]
    with pytest.raises(ValueError):
        buat_ringkasan_kasir(menu, [{"nama": "Roti", "jumlah": 2}])


def test_presensi_menghitung_hadir():
    data = [
        {"nim": "1", "nama": "A", "pertemuan": "P1", "status": "Hadir"},
        {"nim": "2", "nama": "B", "pertemuan": "P1", "status": "Alpa"},
    ]
    hasil = buat_rekap_presensi(data)
    assert hasil["persentase_hadir"] == 50.0
    assert len(hasil["hadir"]) == 1


def test_perpustakaan_menghitung_denda():
    katalog = [{"kode": "A1", "judul": "Buku", "penulis": "Penulis", "status": "Tersedia"}]
    riwayat = [{"peminjam": "A", "judul": "Buku", "hari_terlambat": 2, "denda": 6000}]
    hasil = buat_ringkasan_perpustakaan(katalog, riwayat, "A1")
    assert hasil["total_denda"] == 6000
    assert hasil["buku_dicari"]["judul"] == "Buku"


def test_keuangan_menghitung_saldo():
    transaksi = [
        {"tanggal": "2026-01-01", "jenis": "pemasukan", "kategori": "Gaji", "jumlah": 100000},
        {"tanggal": "2026-01-02", "jenis": "pengeluaran", "kategori": "Makan", "jumlah": 25000},
    ]
    hasil = buat_ringkasan_keuangan(transaksi)
    assert hasil["saldo"] == 75000


def test_nilai_menghitung_persentase_lulus():
    daftar = [
        {"nim": "1", "nama": "A", "nilai_akhir": 80},
        {"nim": "2", "nama": "B", "nilai_akhir": 50},
    ]
    komponen = [{"komponen": "UAS", "skor": 80, "bobot": 100, "nilai_berbobot": 80}]
    hasil = buat_rekap_nilai(daftar, komponen)
    assert hasil["persentase_lulus"] == 50.0
    assert hasil["ranking"][0]["nama"] == "A"
