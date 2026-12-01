from create_data import daftar_minuman
daftar_minuman = daftar_minuman
def update_data():
    while True:
        print("Apa yang Igin Anda Update?")
        print("1. Harga Barang")
        print("2. Stok Barang")
        pilihan = input("Masukkan Pilihan Anda: ")
        if pilihan == "1":
            try:
                indeks = int(input("Masukkan Nomor Minuman yang Ingin di Ganti: "))-1
                try:
                    indeks > len(daftar_minuman["minuman"]) or indeks < 0
                    harga_baru = int(input("Masukkan Harga Baru: "))
                    if harga_baru == "":
                        print("Input tidak boleh kosong!")
                        input("Tekan Enter Untuk Kembali...")
                        break
                    try:
                        harga_baru = int(input("Masukkan Harga Baru: "))
                        if harga_baru == "":
                            print("Input tidak boleh kosong!")
                            input("Tekan Enter Untuk Kembali...")
                        elif harga_baru < 1000:
                            print("Harga minimal 1000!")
                            input("Tekan Enter Untuk Kembali...")
                        else:
                            daftar_minuman["minuman"][indeks][1] = harga_baru
                            print("Harga Baru Berhasil Ditambahkan!")
                            input("Tekan Enter Untuk Kembali...")
                    except ValueError:
                        print("Hanya Menerima Input Angka!")
                        input("Tekan Enter Untuk Kembali...")
                except IndexError:
                    print("Jangkauan Tidak Tersedia!")
                    input("Tekan Enter Untuk Kembali...")
                    break
            except ValueError:
                print("Hanya Menerima Input Angka!")
                input("Tekan Enter Untuk Kembali...")
            return daftar_minuman        
        elif pilihan == "2":
            try:
                indeks = int(input("Masukkan Nomor Minuman yang Ingin di Ganti: "))-1
                if indeks > len(daftar_minuman["minuman"]) or indeks < 0:
                    print("Jangkauan Tidak Tersedia!")
                    input("Tekan Enter Untuk Kembali...")   
                    try:
                        stok_baru = int(input("Masukkan Stok Baru: "))
                        if stok_baru == "":
                            print("Input Tidak Boleh Kosong!")
                            input("Tekan Enter Untuk Kembali...")
                        elif stok_baru < 0:
                            print("Stok Tidak Boleh Negatif")
                            input("Tekan Enter Untuk Kembali...")
                        else:
                            daftar_minuman["minuman"][indeks][2] = stok_baru
                            print("Stok Baru Berhasil Ditambahkan!")
                            input("Tekan Enter Untuk Kembali...")
                    except ValueError:
                        print("Hanya Menerima Input Angka!")
                        input("Tekan Enter Untuk Kembali...")    
            except ValueError:
                print("Hanya Menerima Input Angka!")
                input("Tekan Enter Untuk Kembali...")    
        else:
            print("pilihan Tidak Valid!")
            input("Tekan Enter Untuk Kembali...")
        return daftar_minuman