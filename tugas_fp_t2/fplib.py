"""Library fungsi umum untuk lima aplikasi pemrograman fungsional.

Semua fungsi menerima data sebagai argumen dan mengembalikan hasil baru.
Fungsi pada modul ini tidak mengubah koleksi masukan.
"""
from functools import reduce
from typing import Any, Callable, Iterable


def hitung_total(data: Iterable[dict], key: str) -> int | float:
    """Menjumlahkan seluruh nilai pada key tertentu."""
    return reduce(lambda total, item: total + item[key], data, 0)


def filter_data(data: Iterable[Any], kondisi_func: Callable[[Any], bool]) -> list:
    """Menghasilkan list baru berisi elemen yang memenuhi kondisi."""
    return list(filter(kondisi_func, data))


def cari_data(data: Iterable[dict], key: str, value: Any) -> dict | None:
    """Mengembalikan elemen pertama yang cocok, atau None jika tidak ditemukan."""
    return next((item for item in data if item.get(key) == value), None)


def urutkan_data(data: Iterable[dict], key: str, reverse: bool = False) -> list:
    """Menghasilkan list baru yang diurutkan berdasarkan key."""
    return sorted(data, key=lambda item: item[key], reverse=reverse)


def format_mata_uang(amount: int | float) -> str:
    """Memformat angka ke Rupiah dengan pemisah ribuan titik dan desimal koma."""
    teks = f"{amount:,.2f}"
    teks = teks.replace(",", "#").replace(".", ",").replace("#", ".")
    return f"Rp {teks}"


def hitung_persentase(part: int | float, total: int | float) -> float:
    """Menghitung persentase; mengembalikan 0.0 jika total bernilai nol."""
    if total == 0:
        return 0.0
    return round(part / total * 100, 2)


def ekstrak_kolom(data: Iterable[dict], key: str) -> list:
    """Mengambil seluruh nilai dari satu kolom menjadi list baru."""
    return list(map(lambda item: item[key], data))


def kelompokkan_data(data: Iterable[dict], key: str) -> dict:
    """Mengelompokkan data ke dictionary berdasarkan nilai pada key."""
    return reduce(
        lambda hasil, item: {
            **hasil,
            item[key]: [*hasil.get(item[key], []), item],
        },
        data,
        {},
    )
