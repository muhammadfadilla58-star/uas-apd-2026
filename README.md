# Aplikasi Manajemen Stok Minuman

Aplikasi terminal sederhana untuk mengelola daftar minuman dan stoknya. Aplikasi menyediakan menu berbeda untuk admin dan pengguna.

## Fitur

- Registrasi dan login dengan role `admin` atau `pengguna`.
- Admin dapat menambah, menampilkan, memperbarui harga atau stok, dan menghapus minuman.
- Pengguna dapat melihat daftar minuman.
- Daftar minuman dapat ditampilkan menurut urutan awal, nama secara alfabetis, atau harga dari tertinggi.
- Status stok ditampilkan sebagai **Stok Tersedia** atau **Stok Habis**.
- Validasi input untuk nama, harga, stok, dan indeks minuman.

## Persyaratan

- Python 3
- Pustaka `inquirer` dan `prettytable`

Pasang pustaka yang diperlukan:

```powershell
py -m pip install inquirer prettytable
```

## Menjalankan aplikasi

Jalankan perintah berikut dari folder proyek:

```powershell
py main.py
```

Pilih **Registrasi** untuk membuat akun, lalu **Login** untuk masuk. Saat registrasi, masukkan role `admin` atau `pengguna`.

## Struktur file

| File | Keterangan |
| --- | --- |
| `main.py` | Titik masuk aplikasi, menu, registrasi, login, dan pemeriksaan role. |
| `create_data.py` | Data awal minuman dan fungsi untuk menambahkan minuman. |
| `read_data.py` | Menampilkan daftar minuman dengan pilihan pengurutan. |
| `update_data.py` | Memperbarui harga atau stok minuman. |
| `delete_data.py` | Menghapus minuman berdasarkan nomor urut. |
| `daftar_minuman.py` | Menampilkan daftar minuman dalam bentuk tabel ringkas. |
| `stok_minuman.py` | Implementasi aplikasi alternatif/versi sebelumnya. Gunakan `main.py` sebagai titik masuk utama. |

## Catatan

Akun dan data minuman disimpan di memori program, bukan di file atau basis data. Akun yang dibuat dan perubahan pada daftar minuman akan hilang saat aplikasi ditutup. Daftar minuman awal berisi Sprite, Fanta, Coca Cola, Ultra Milk, dan Soya.
