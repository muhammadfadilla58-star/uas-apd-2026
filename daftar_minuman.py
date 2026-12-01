from prettytable import PrettyTable
from create_data import daftar_minuman
daftar_minuman = daftar_minuman
def tampilkan_daftar_minuman():
    tabel = PrettyTable()
    no = 1
    tabel.field_names = ["No", "Nama Minuman", "Harga", "Stok"]
    for minuman in daftar_minuman["minuman"]:
        tabel.add_row([
        no,
        minuman[0],
        minuman[1],
        minuman[2]
        ])
        no += 1
    tabel.align["Nama Minuman"] = "l"
    print(tabel)