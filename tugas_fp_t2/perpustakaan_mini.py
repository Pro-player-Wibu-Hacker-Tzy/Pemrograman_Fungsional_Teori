"""Aplikasi perpustakaan mini: katalog, pencarian, dan denda."""
import fplib

KATALOG = [
    {"kode": "B001", "judul": "Clean Code", "penulis": "Robert C. Martin", "status": "Dipinjam"},
    {"kode": "B002", "judul": "Python Dasar", "penulis": "Tim Pengajar", "status": "Tersedia"},
    {"kode": "B003", "judul": "Algoritma dan Pemrograman", "penulis": "R. S. Pressman", "status": "Tersedia"},
    {"kode": "B004", "judul": "Basis Data", "penulis": "Abdul Kadir", "status": "Dipinjam"},
]

RIWAYAT_PINJAM = [
    {"peminjam": "Andi", "judul": "Clean Code", "hari_terlambat": 2, "denda": 5000},
    {"peminjam": "Budi", "judul": "Algoritma", "hari_terlambat": 0, "denda": 0},
    {"peminjam": "Andi", "judul": "Database", "hari_terlambat": 1, "denda": 3000},
]


def buat_ringkasan_perpustakaan(katalog, riwayat, kode_dicari=None):
    """Mengolah katalog dan riwayat pinjam tanpa mengubah data sumber."""
    tersedia = fplib.filter_data(katalog, lambda buku: buku["status"] == "Tersedia")
    katalog_urut = fplib.urutkan_data(katalog, "judul")
    total_denda = fplib.hitung_total(riwayat, "denda")
    kelompok_peminjam = fplib.kelompokkan_data(riwayat, "peminjam")
    daftar_denda = fplib.ekstrak_kolom(riwayat, "denda")
    buku = fplib.cari_data(katalog, "kode", kode_dicari) if kode_dicari else None
    return {
        "buku_tersedia": tersedia,
        "katalog_urut": katalog_urut,
        "total_denda": total_denda,
        "kelompok_peminjam": kelompok_peminjam,
        "daftar_denda": daftar_denda,
        "buku_dicari": buku,
    }


def main():
    hasil = buat_ringkasan_perpustakaan(KATALOG, RIWAYAT_PINJAM, "B002")
    print("=== PERPUSTAKAAN MINI ===")
    print("\nBuku tersedia:")
    for buku in hasil["buku_tersedia"]:
        print(f"- {buku['kode']} | {buku['judul']} — {buku['penulis']}")
    print("\nKatalog berdasarkan judul:")
    for buku in hasil["katalog_urut"]:
        print(f"- {buku['judul']} ({buku['status']})")
    print("\nBuku yang dicari:", hasil["buku_dicari"])
    print("Total denda:", fplib.format_mata_uang(hasil["total_denda"]))
    print("Denda per transaksi:", hasil["daftar_denda"])


if __name__ == "__main__":
    main()
