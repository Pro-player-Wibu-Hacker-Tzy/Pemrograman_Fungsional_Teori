"""Aplikasi keuangan pribadi: ringkasan arus kas dan kategori transaksi."""
import fplib

DATA_TRANSAKSI = [
    {"tanggal": "2026-10-01", "keterangan": "Gaji", "kategori": "Pemasukan", "jenis": "pemasukan", "jumlah": 5000000},
    {"tanggal": "2026-10-03", "keterangan": "Belanja", "kategori": "Makanan", "jenis": "pengeluaran", "jumlah": 250000},
    {"tanggal": "2026-10-05", "keterangan": "Transport", "kategori": "Transportasi", "jenis": "pengeluaran", "jumlah": 100000},
    {"tanggal": "2026-10-07", "keterangan": "Freelance", "kategori": "Pemasukan", "jenis": "pemasukan", "jumlah": 750000},
    {"tanggal": "2026-10-09", "keterangan": "Pulsa", "kategori": "Komunikasi", "jenis": "pengeluaran", "jumlah": 75000},
]


def buat_ringkasan_keuangan(transaksi):
    """Menghitung pemasukan, pengeluaran, saldo, dan rekap kategori."""
    pemasukan_data = fplib.filter_data(transaksi, lambda item: item["jenis"] == "pemasukan")
    pengeluaran_data = fplib.filter_data(transaksi, lambda item: item["jenis"] == "pengeluaran")
    pemasukan = fplib.hitung_total(pemasukan_data, "jumlah")
    pengeluaran = fplib.hitung_total(pengeluaran_data, "jumlah")
    per_kategori = fplib.kelompokkan_data(transaksi, "kategori")
    transaksi_terbaru = fplib.urutkan_data(transaksi, "tanggal", reverse=True)
    return {
        "pemasukan": pemasukan,
        "pengeluaran": pengeluaran,
        "saldo": pemasukan - pengeluaran,
        "per_kategori": per_kategori,
        "transaksi_terbaru": transaksi_terbaru,
    }


def main():
    hasil = buat_ringkasan_keuangan(DATA_TRANSAKSI)
    print("=== KEUANGAN PRIBADI ===")
    print("Total pemasukan :", fplib.format_mata_uang(hasil["pemasukan"]))
    print("Total pengeluaran:", fplib.format_mata_uang(hasil["pengeluaran"]))
    print("Saldo akhir      :", fplib.format_mata_uang(hasil["saldo"]))
    print("\nTransaksi terbaru:")
    for item in hasil["transaksi_terbaru"]:
        print(f"- {item['tanggal']} | {item['keterangan']} | {fplib.format_mata_uang(item['jumlah'])}")
    print("\nJumlah transaksi per kategori:")
    for kategori, daftar in hasil["per_kategori"].items():
        print(f"- {kategori}: {len(daftar)} transaksi")


if __name__ == "__main__":
    main()
