"""Aplikasi presensi kelas: rekap kehadiran per mahasiswa dan pertemuan."""
import fplib

DATA_ABSEN = [
    {"nim": "202310370110353", "nama": "Andi", "pertemuan": "Pertemuan 1", "status": "Hadir"},
    {"nim": "202310370110354", "nama": "Budi", "pertemuan": "Pertemuan 1", "status": "Alpa"},
    {"nim": "202310370110353", "nama": "Andi", "pertemuan": "Pertemuan 2", "status": "Hadir"},
    {"nim": "202310370110355", "nama": "Citra", "pertemuan": "Pertemuan 2", "status": "Izin"},
    {"nim": "202310370110354", "nama": "Budi", "pertemuan": "Pertemuan 2", "status": "Hadir"},
]


def buat_rekap_presensi(data_absen, nim_dicari=None):
    """Menghasilkan rekap presensi berdasarkan data yang diberikan."""
    hadir = fplib.filter_data(data_absen, lambda item: item["status"] == "Hadir")
    pertemuan = fplib.kelompokkan_data(data_absen, "pertemuan")
    daftar_nama = fplib.ekstrak_kolom(data_absen, "nama")
    mahasiswa = (
        fplib.filter_data(data_absen, lambda item: item["nim"] == nim_dicari)
        if nim_dicari
        else []
    )
    jumlah_pertemuan = len(pertemuan)
    persentase_hadir = fplib.hitung_persentase(len(hadir), len(data_absen))
    return {
        "hadir": hadir,
        "rekap_pertemuan": pertemuan,
        "daftar_nama": daftar_nama,
        "data_mahasiswa": mahasiswa,
        "jumlah_pertemuan": jumlah_pertemuan,
        "persentase_hadir": persentase_hadir,
    }


def main():
    rekap = buat_rekap_presensi(DATA_ABSEN, "202310370110353")
    print("=== PRESENSI KELAS ===")
    print("\nDaftar mahasiswa hadir:")
    for item in rekap["hadir"]:
        print(f"- {item['nama']} | {item['pertemuan']}")
    print("\nRekap per pertemuan:")
    for nama_pertemuan, daftar in rekap["rekap_pertemuan"].items():
        print(f"- {nama_pertemuan}: {len(daftar)} mahasiswa tercatat")
    print("\nRiwayat NIM 202310370110353:", rekap["data_mahasiswa"])
    print("Persentase hadir dari seluruh catatan:", f"{rekap['persentase_hadir']}%")


if __name__ == "__main__":
    main()
