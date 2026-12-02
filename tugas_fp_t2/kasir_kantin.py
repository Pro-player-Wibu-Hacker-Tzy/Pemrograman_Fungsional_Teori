"""Aplikasi kasir kantin: katalog menu dan ringkasan keranjang."""
import fplib

MENU = [
    {"nama": "Nasi Goreng", "harga": 15000, "stok": 10},
    {"nama": "Mie Goreng", "harga": 12000, "stok": 8},
    {"nama": "Es Teh", "harga": 5000, "stok": 20},
    {"nama": "Sup Ayam", "harga": 10000, "stok": 0},
]

KERANJANG = [
    {"nama": "Nasi Goreng", "jumlah": 2},
    {"nama": "Es Teh", "jumlah": 1},
]


def buat_ringkasan_kasir(menu, keranjang):
    """Membuat ringkasan belanja tanpa mengubah data menu/keranjang."""
    menu_aktif = fplib.filter_data(menu, lambda item: item["stok"] > 0)
    menu_termurah = fplib.urutkan_data(menu_aktif, "harga")
    nama_menu = fplib.ekstrak_kolom(menu_aktif, "nama")

    detail = []
    for pesanan in keranjang:
        produk = fplib.cari_data(menu, "nama", pesanan["nama"])
        if produk is None:
            raise ValueError(f"Menu '{pesanan['nama']}' tidak ditemukan.")
        jumlah = pesanan["jumlah"]
        if jumlah <= 0:
            raise ValueError("Jumlah pesanan harus lebih dari nol.")
        if jumlah > produk["stok"]:
            raise ValueError(f"Stok {produk['nama']} tidak mencukupi.")
        detail.append({
            "nama": produk["nama"],
            "jumlah": jumlah,
            "harga_satuan": produk["harga"],
            "subtotal": produk["harga"] * jumlah,
        })

    total = fplib.hitung_total(detail, "subtotal")
    subtotal_nasi = fplib.hitung_total(
        fplib.filter_data(detail, lambda item: item["nama"] == "Nasi Goreng"),
        "subtotal",
    )
    return {
        "menu_aktif": menu_aktif,
        "menu_termurah": menu_termurah,
        "nama_menu": nama_menu,
        "detail": detail,
        "total": total,
        "persentase_nasi_goreng": fplib.hitung_persentase(subtotal_nasi, total),
    }


def main():
    ringkasan = buat_ringkasan_kasir(MENU, KERANJANG)
    print("=== KASIR KANTIN ===")
    print("\nMenu tersedia:")
    for item in ringkasan["menu_aktif"]:
        print(f"- {item['nama']}: {fplib.format_mata_uang(item['harga'])} (stok {item['stok']})")
    print("\nKeranjang:")
    for item in ringkasan["detail"]:
        print(f"- {item['nama']} x{item['jumlah']} = {fplib.format_mata_uang(item['subtotal'])}")
    print("Total:", fplib.format_mata_uang(ringkasan["total"]))
    print(f"Kontribusi Nasi Goreng: {ringkasan['persentase_nasi_goreng']}%")


if __name__ == "__main__":
    main()
