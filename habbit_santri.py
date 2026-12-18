

# NAMA_FILE = "kebiasaan.txt"
# target_hari = 7

# def muat_data():
#     """Membaca file dan mengembalikan dict {kebiasaan: jumlah_hari}."""
#     data = {}
#     try:
#         with open(NAMA_FILE, "r") as berkas:
#             for baris in berkas:
#                 kebiasaan, jumlah = baris.strip().split(",")
#                 data[kebiasaan] = int(jumlah)
#     except FileNotFoundError:
#         pass   # belum ada file = mulai dari data kosong
#     return data


# def simpan_data(data):
#     """Menulis ulang seluruh dict ke file."""
#     with open(NAMA_FILE, "w") as berkas:
#         for kebiasaan, jumlah in data.items():
#             berkas.write(f"{kebiasaan},{jumlah}\n")

# def cari_terajin(data):
#     """Mengembalikan nama kebiasaan dengan jumlah hari terbanyak."""
#     if not data:
#         return None
#     return max(data, key=data.get)

# def tandai_hari_ini(data, kebiasaan):
#     """Menambah 1 hari pada kebiasaan. Membuat entri baru jika belum ada."""
#     data[kebiasaan] = data.get(kebiasaan, 0) + 1

# def hapus_data(data):
#     """Menghapus satu kebiasaan dari data."""
#     if not data:
#         print("Belum ada kebiasaan yang dicatat.")
#         return

#     kebiasaan = input("Nama kebiasaan yang mau dihapus: ").strip().title()
#     if kebiasaan in data:
#         data.pop(kebiasaan)
#         print(f"{kebiasaan} berhasil dihapus.")
#     else:
#         print("Kebiasaan tidak ditemukan.")



# def tampilkan_progres(data, target_hari):
#     """Menampilkan setiap kebiasaan beserta bar sederhana."""
#     if len(data) == 0:
#         print("Belum ada kebiasaan yang dicatat.")
#         return
#     for kebiasaan, jumlah in data.items():
#         persen = (jumlah / target_hari) * 100
#         print(f"{kebiasaan:<18} {persen:.2f}% {jumlah} / {target_hari} hari")
#         if jumlah == target_hari:
#             print("🔥 Seminggu penuh, istiqomah!")
#             return
#     terajin=cari_terajin(data)
#     if terajin:
#         print(f"Paling rajin: {terajin} ({data[terajin]} hari)")


# def main():
#     data = muat_data()
#     while True:
#         print("\n=== PELACAK KEBIASAAN BAIK ===")
#         print("1. Tandai kebiasaan hari ini")
#         print("2. Lihat progres")
#         print("3. Simpan & keluar")
#         print("4. Hapus Kebiasaan")
#         pilihan = input("Pilih menu (1-4): ")

#         if pilihan == "1":
#             kebiasaan = input("Nama kebiasaan (contoh: Sholat Dhuha): ").strip().title()
#             if kebiasaan == "":
#                 print("❌ Nama tidak boleh kosong!")
#             else:
#                 tandai_hari_ini(data, kebiasaan)
#                 print(f"✅ {kebiasaan} ditandai. Total: {data[kebiasaan]} hari")
#         elif pilihan == "2":
#             tampilkan_progres(data, target_hari)
#         elif pilihan == "3":
#             simpan_data(data)
#             print("Data tersimpan. Istiqomah ya! 🌟")
#             break
#         elif pilihan == "4":
#             hapus_data(data)
#         else:
#             print("❌ Pilihan tidak ada, coba lagi.")


# if __name__ == "__main__":
#     main()




from datetime import date

NAMA_FILE = "kebiasaan.txt"
target_hari = 7

def muat_data():
    """Membaca file dan mengembalikan dict {kebiasaan: jumlah_hari}."""
    data = {}
    try:
        with open(NAMA_FILE, "r") as berkas:
            for baris in berkas:
                bagian = baris.strip().split(",")

                kebiasaan = bagian[0]
                jumlah = int(bagian[1])
                tanggal = bagian[2] if len(bagian) > 2 else ""

                data[kebiasaan] = {
                    "jumlah": jumlah,
                    "tanggal": tanggal
                }

    except FileNotFoundError:
        pass   # belum ada file = mulai dari data kosong
    return data


def simpan_data(data):
    """Menulis ulang seluruh dict ke file."""
    with open(NAMA_FILE, "w") as berkas:
        for kebiasaan, info in data.items():
            berkas.write(
                f"{kebiasaan},{info['jumlah']},{info['tanggal']}\n"
            )


def cari_terajin(data):
    """Mengembalikan nama kebiasaan dengan jumlah hari terbanyak."""
    if not data:
        return None
    return max(data, key=lambda k: data[k]["jumlah"])


def tandai_hari_ini(data, kebiasaan):
    """Menambah 1 hari pada kebiasaan. Membuat entri baru jika belum ada."""

    hari_ini = date.today().isoformat()

    if kebiasaan not in data:
        data[kebiasaan] = {
            "jumlah": 0,
            "tanggal": ""
        }

    if data[kebiasaan]["tanggal"] == hari_ini:
        return False

    data[kebiasaan]["jumlah"] += 1
    data[kebiasaan]["tanggal"] = hari_ini

    return True


def hapus_data(data):
    """Menghapus satu kebiasaan dari data."""
    if not data:
        print("Belum ada kebiasaan yang dicatat.")
        return

    kebiasaan = input("Nama kebiasaan yang mau dihapus: ").strip().title()
    if kebiasaan in data:
        data.pop(kebiasaan)
        print(f"{kebiasaan} berhasil dihapus.")
    else:
        print("Kebiasaan tidak ditemukan.")


def tampilkan_progres(data, target_hari):
    """Menampilkan setiap kebiasaan beserta bar sederhana."""
    if len(data) == 0:
        print("Belum ada kebiasaan yang dicatat.")
        return

    for kebiasaan, info in data.items():
        jumlah = info["jumlah"]
        persen = (jumlah / target_hari) * 100

        print(f"{kebiasaan:<18} {persen:.2f}% {jumlah} / {target_hari} hari")
        print(f"Terakhir ditandai: {info['tanggal']}")

        if jumlah == target_hari:
            print("🔥 Seminggu penuh, istiqomah!")

    terajin = cari_terajin(data)
    if terajin:
        print(f"Paling rajin: {terajin} ({data[terajin]['jumlah']} hari)")


def main():
    data = muat_data()
    while True:
        print("\n=== PELACAK KEBIASAAN BAIK ===")
        print("1. Tandai kebiasaan hari ini")
        print("2. Lihat progres")
        print("3. Simpan & keluar")
        print("4. Hapus Kebiasaan")
        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            kebiasaan = input("Nama kebiasaan (contoh: Sholat Dhuha): ").strip().title()
            if kebiasaan == "":
                print("❌ Nama tidak boleh kosong!")
            else:
                berhasil = tandai_hari_ini(data, kebiasaan)

                if berhasil:
                    print(f"✅ {kebiasaan} ditandai. Total: {data[kebiasaan]['jumlah']} hari")
                else:
                    print("⚠️ Kebiasaan ini sudah ditandai hari ini!")

        elif pilihan == "2":
            tampilkan_progres(data, target_hari)

        elif pilihan == "3":
            simpan_data(data)
            print("Data tersimpan. Istiqomah ya! 🌟")
            break

        elif pilihan == "4":
            hapus_data(data)

        else:
            print("❌ Pilihan tidak ada, coba lagi.")


if __name__ == "__main__":
    main()
