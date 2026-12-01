from math import isfinite

from create_data import daftar_minuman


def update_data():
    minuman = daftar_minuman["minuman"]
    input_non_angka = 0

    while True:
        print("Apa yang Ingin Anda Update?")
        print("1. Harga Barang")
        print("2. Stok Barang")

        try:
            pilihan = int(input("Masukkan Pilihan Anda: "))
        except ValueError:
            print("Pilihan harus berupa angka.")
            input_non_angka += 1
            if input_non_angka >= 3:
                print("Terlalu banyak input tidak valid. Kembali ke menu admin.")
                return daftar_minuman
            continue

        if pilihan in (1, 2):
            break
        print("Pilihan tidak valid. Pilih 1 atau 2.")

    if not minuman:
        print("Daftar minuman kosong; tidak ada data untuk diperbarui.")
        return daftar_minuman

    while True:
        try:
            nomor_urut = int(
                input("Masukkan Indeks Minuman yang Ingin di Ganti: ")
            )
        except ValueError:
            print("Indeks harus berupa angka.")
            continue

        if 1 <= nomor_urut <= len(minuman):
            indeks = nomor_urut - 1
            break
        print("Indeks/jangkauan tidak tersedia. Silakan coba lagi.")

    if pilihan == 1:
        while True:
            try:
                harga_baru = float(input("Masukkan Harga Baru: "))
            except ValueError:
                print("Harga harus berupa angka.")
                continue

            if not isfinite(harga_baru) or harga_baru < 0:
                print("Harga harus berupa angka valid dan tidak negatif.")
                continue

            minuman[indeks][1] = (
                int(harga_baru) if harga_baru.is_integer() else harga_baru
            )
            print("Harga Baru Berhasil Ditambahkan!")
            break
    else:
        while True:
            try:
                stok_baru = int(input("Masukkan Stok Baru: "))
            except ValueError:
                print("Stok harus berupa angka bulat.")
                continue

            if stok_baru < 0:
                print("Stok tidak boleh negatif.")
                continue

            minuman[indeks][2] = stok_baru
            print("Stok Baru Berhasil Ditambahkan!")
            break

    return daftar_minuman
