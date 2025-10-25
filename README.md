# Tkinter Kepegawaian
Aplikasi manajemen pegawai sederhana menggunakan Python Tkinter dan MySQL.  
Project ini dibuat sebagai latihan membuat aplikasi GUI yang terhubung ke database.

## Fitur
- Login admin dan user
- Halaman admin untuk tambah, update, hapus data pegawai
- Halaman profil user
- Tampilan tabel pegawai menggunakan Treeview
- Dropdown dan radio button untuk pilihan provinsi dan status pegawai

## Struktur File
- `main.py` : kode Python utama aplikasi
- `dbkepegawaian.sql` : file SQL untuk membuat database
- `LOGO SEKOLAH.png` : logo aplikasi

## Teknologi
- Python 3.xs
- Tkinter (GUI)
- PyMySQL (koneksi MySQL)
- Pillow (untuk menampilkan gambar)

## Cara Menjalankan
1. Import file `dbkepegawaian.sql` ke MySQL untuk membuat database.
2. Install library Python yang dibutuhkan:
   ```bash
   pip install pymysql pillow
