import inquirer
from prettytable import PrettyTable
from create_data import daftar_minuman
daftar_minuman = daftar_minuman


def baca_data():
    pertanyaan = [
        inquirer.List(
            "pengurutan",
            message="Pilih Pengurutan Daftar Minuman",
            choices=["Urutan Awal", "Sorting Alfabet", "Sorting Harga"],
        )
    ]
    jawaban = inquirer.prompt(pertanyaan)
    if jawaban is None:
        return

    minuman_list = daftar_minuman["minuman"]
    if jawaban["pengurutan"] == "Sorting Alfabet":
        minuman_list = sorted(minuman_list, key=lambda minuman: minuman[0].casefold())
    elif jawaban["pengurutan"] == "Sorting Harga":
        minuman_list = sorted(minuman_list, key=lambda minuman: minuman[1], reverse=True)

    print("\n=======DAFTAR MINUMAN=======")
    tabel = PrettyTable()
    no = 1
    tabel.field_names = ["No", "Nama Minuman", "Harga", "Stok", "Status"]
    for minuman in minuman_list:
        stok_tersedia = minuman[2] > 0
        status_stok = "Stok Tersedia" if stok_tersedia else "Stok Habis"
        tabel.add_row([
            no,
            minuman[0],
            minuman[1],
            minuman[2],
            status_stok
        ])
        no += 1
    tabel.align["Nama Minuman"] = "l"
    print(tabel)
    input("Tekan Enter Untuk Kembali...")
