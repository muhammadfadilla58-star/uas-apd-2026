from create_data import daftar_minuman
daftar_minuman = daftar_minuman
def hapus_data(hapus):
    while True:
        try:
            hapus = int(hapus)-1
            if hapus < 0 or hapus >= len(daftar_minuman["minuman"]):
                print("Jangkauan Tidak Tersedia!")
                input("Tekan Enter Untuk Kembali...")
                return daftar_minuman
            else:
                del daftar_minuman["minuman"][hapus]
                print("Data Berhasil Dihapus!")
                input("Tekan Enter Untuk Kembali...")
                return daftar_minuman
        except ValueError:
            print("Hanya Menerima Input Angka!")
            input("Tekan Enter Untuk Kembali...")
            break