from create_data import daftar_minuman


def update_data():
    minuman = daftar_minuman["minuman"]

    while True:
        print("Apa yang Ingin Anda Update?")
        print("1. Harga Barang")
        print("2. Stok Barang")
        print("3. Kembali")

        try:
            pilihan = int(input("Masukkan Pilihan Anda: "))
        except ValueError:
            print("Pilihan harus berupa angka.")
            continue

        if pilihan == 3:
            return daftar_minuman
        if pilihan in (1, 2):
            break
        print("Pilihan tidak valid. Pilih 1, 2, atau 3.")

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
            input("Tekan Enter Untuk Kembali...")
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
                input("Tekan Enter Untuk Kembali...")
                continue

            if (
                harga_baru != harga_baru
                or harga_baru == float("inf")
                or harga_baru < 0
            ):
                print("Harga harus berupa angka valid dan tidak negatif.")
                continue

            if harga_baru < 1000:
                print("Harga minimal 1000.")
                continue

            minuman[indeks][1] = (
                int(harga_baru) if harga_baru.is_integer() else harga_baru
            )
            print("Harga Baru Berhasil Ditambahkan!")
            input("Tekan Enter Untuk Kembali...")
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
                input("Tekan Enter Untuk Kembali...")
                continue

            minuman[indeks][2] = stok_baru
            print("Stok Baru Berhasil Ditambahkan!")
            input("Tekan Enter Untuk Kembali...")
            break

    return daftar_minuman
