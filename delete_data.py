from create_data import daftar_minuman
daftar_minuman = daftar_minuman
def hapus_data(hapus):
    try:
        hapus = int(hapus)-1
        if hapus > len(daftar_minuman["minuman"]) or hapus < 1:
            print("Jangkauan Tidak Tersedia!")
            input("Tekan Enter Untuk Kembali...")
        elif hapus == "":
            print("Input Tidak Boleh Kosong!")                      
            input("Tekan Enter Untuk Kembali...")
        else:
            del daftar_minuman["minuman"][hapus]
            print("Data Berhasil Dihapus!")
            input("Tekan Enter Untuk Kembali...")
            return daftar_minuman
    except ValueError:
        print("Hanya Menerima Input Angka!")
        input("Tekan Enter Untuk Kembali...")