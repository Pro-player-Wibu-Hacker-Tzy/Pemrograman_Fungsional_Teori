"""Aplikasi nilai mahasiswa: nilai akhir, kelulusan, dan peringkat."""
import fplib

DAFTAR_NILAI = [
    {"nim": "202310370110353", "nama": "Andi", "nilai_akhir": 85},
    {"nim": "202310370110354", "nama": "Budi", "nilai_akhir": 55},
    {"nim": "202310370110355", "nama": "Citra", "nilai_akhir": 70},
    {"nim": "202310370110356", "nama": "Dewi", "nilai_akhir": 92},
]

KOMPONEN_NILAI = [
    {"komponen": "Tugas", "skor": 90, "bobot": 20, "nilai_berbobot": 18},
    {"komponen": "UTS", "skor": 80, "bobot": 30, "nilai_berbobot": 24},
    {"komponen": "UAS", "skor": 90, "bobot": 50, "nilai_berbobot": 45},
]


def buat_rekap_nilai(daftar_nilai, komponen_nilai, nim_dicari=None):
    """Menyusun peringkat, daftar kelulusan, dan ringkasan komponen."""
    ranking = fplib.urutkan_data(daftar_nilai, "nilai_akhir", reverse=True)
    lulus = fplib.filter_data(daftar_nilai, lambda item: item["nilai_akhir"] >= 60)
    total_skor = fplib.hitung_total(komponen_nilai, "skor")
    nilai_berbobot = fplib.hitung_total(komponen_nilai, "nilai_berbobot")
    mahasiswa = fplib.cari_data(daftar_nilai, "nim", nim_dicari) if nim_dicari else None
    return {
        "ranking": ranking,
        "lulus": lulus,
        "total_skor_komponen": total_skor,
        "nilai_akhir_contoh": nilai_berbobot,
        "mahasiswa_dicari": mahasiswa,
        "persentase_lulus": fplib.hitung_persentase(len(lulus), len(daftar_nilai)),
    }


def main():
    hasil = buat_rekap_nilai(DAFTAR_NILAI, KOMPONEN_NILAI, "202310370110353")
    print("=== NILAI MAHASISWA ===")
    print("Total skor komponen:", hasil["total_skor_komponen"])
    print("Contoh nilai berbobot:", hasil["nilai_akhir_contoh"])
    print("\nPeringkat:")
    for nomor, mahasiswa in enumerate(hasil["ranking"], start=1):
        print(f"{nomor}. {mahasiswa['nama']} — {mahasiswa['nilai_akhir']}")
    print("\nMahasiswa lulus:", [item["nama"] for item in hasil["lulus"]])
    print("Data mahasiswa dicari:", hasil["mahasiswa_dicari"])
    print(f"Persentase kelulusan: {hasil['persentase_lulus']}%")


if __name__ == "__main__":
    main()
