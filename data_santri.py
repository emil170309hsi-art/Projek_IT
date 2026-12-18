# validator_santri.py
# Validator Data Santri (Regex)
import re

POLA_NIS = r"^24\d{4}$"          # diawali 24 dan diikuti tepat 4 digit angka (total 6 digit)
POLA_HP = r"^08\d{8,11}$"         # diawali 08 dan diikuti 8 - 11 digit angka (total 10 - 13 digit)
POLA_EMAIL = r"^\w+@\w+\.\w+$"   # format dasar username@domain.ekstensi
POLA_KELAS = r"^\w+-\d$"          # diawali huruf/angka, tanda '-', dan diakhiri 1 angka


def cek_format(pola, teks):
    """Mengembalikan True jika seluruh teks cocok dengan pola."""
    return re.search(pola, teks) is not None


def cek_nis_ganda(nis):
    """Mengecek apakah NIS sudah ada di file."""
    nis_bersih = nis.strip()
    try:
        with open("santri_valid.txt", "r") as berkas:
            for baris in berkas:
                kolom = [bagian.strip() for bagian in baris.strip().split(",")]
                if len(kolom) >= 3 and kolom[2] == nis_bersih:
                    return True
    except FileNotFoundError:
        return False

    return False


def validasi_santri(nis, kelas, no_hp, email):
    """Mengembalikan list pesan kesalahan. List kosong = semua data valid."""
    daftar_error = []

    if not cek_format(POLA_NIS, nis):
        daftar_error.append("NIS harus tepat 6 digit angka (diawali 24)")
    elif cek_nis_ganda(nis):
        daftar_error.append("NIS sudah terdaftar !!! Gunakan NIS lain.")

    if not cek_format(POLA_KELAS, kelas):
        daftar_error.append("Format kelas tidak valid (contoh: X-1, XI-2, XII-3)")
    if not cek_format(POLA_HP, no_hp):
        daftar_error.append("No. HP harus diawali 08 dan 10-13 digit")
    if not cek_format(POLA_EMAIL, email):
        daftar_error.append("Format email tidak valid")

    return daftar_error


def simpan_santri_valid(nama, kelas, nis, no_hp, email):
    """Menambahkan data santri yang valid ke file."""
    with open("santri_valid.txt", "a") as berkas:
        berkas.write(f"{nama},{kelas},{nis},{no_hp},{email}\n")


def tampilkan_semua_hp():
    """Menampilkan semua nomor HP yang ada di file."""
    try:
        with open("santri_valid.txt", "r") as berkas:
            data = berkas.read()
    except FileNotFoundError:
        print("\n=== DAFTAR NOMOR HP SANTRI ===")
        print("Belum ada data tersimpan.")
        return

    semua_hp = re.findall(r"08\d{8,11}", data)

    print("\n=== DAFTAR NOMOR HP SANTRI ===")
    if semua_hp:
        for hp in semua_hp:
            print(hp)
    else:
        print("Tidak ada nomor HP ditemukan.")


def main():
    print("=== VALIDATOR DATA SANTRI ===")
    jumlah_valid = 0
    jumlah_ditolak = 0
    nama_ditolak = []

    while True:
        nama_input = input("\nNama santri (ketik 'selesai' untuk berhenti): ").strip()

        if nama_input.lower() == "selesai":
            break

        nama = nama_input.title()
        nis = input("NIS     : ").strip()
        kelas = input("Kelas   : ").strip()
        no_hp = input("No. HP  : ").strip()
        email = input("Email   : ").strip()

        daftar_error = validasi_santri(nis, kelas, no_hp, email)

        if len(daftar_error) == 0:
            simpan_santri_valid(nama, kelas, nis, no_hp, email)
            jumlah_valid += 1
            print("Data valid dan tersimpan.")
        else:
            jumlah_ditolak += 1
            nama_ditolak.append(nama)

            for pesan in daftar_error:
                print(f"- {pesan}")

    print(f"\nRingkasan: {jumlah_valid} valid, {jumlah_ditolak} ditolak.")

    print("Nama santri yang ditolak:")
    for nama in nama_ditolak:
        print(f"- {nama}")

    tampilkan_semua_hp()


if __name__ == "__main__":
    main()
