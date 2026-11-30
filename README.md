# Aplikasi Peminjaman Buku Perpustakaan

Proyek kompre Pemrograman. Server menyediakan katalog buku dan menangani peminjaman serta pengembalian melalui REST API. Klien terminal mengirim permintaan HTTP dan menampilkan respons JSON.

## Identitas dan tautan pengumpulan

- Nama — [Eka Ratna Sari]
- NIM — [2371020068]
- Kelompok — [8]
- Repositori GitHub publik — [isi tautan]
- Video Google Drive — [isi tautan dengan akses Siapa saja yang memiliki link, Viewer]

## Jalankan secara lokal

Gunakan Python 3.12. Aplikasi memakai pustaka bawaan Python.

```console
python app.py
```

Buka terminal kedua dan jalankan perintah berikut secara berurutan.

```console
python client.py list
python client.py detail 3
python client.py borrow 1 "Nama Peminjam"
python client.py borrow 1 "Peminjam Kedua"
python client.py return 1
python client.py detail 999
python client.py borrow 2 ""
```

Perintah di atas menghasilkan status 200, 200, 200, 409, 200, 404, lalu 400. Data disimpan di memori dan kembali ke katalog awal setiap server dimulai ulang.

## REST API

| Metode | Jalur | Keterangan |
| --- | --- | --- |
| GET | `/books` | Daftar buku dan ringkasan ketersediaan |
| GET | `/books/{id}` | Detail buku |
| POST | `/books/{id}/borrow` | Pinjam buku dengan body JSON `{"borrower":"Nama Peminjam"}` |
| POST | `/books/{id}/return` | Kembalikan buku |

Klien mengirim permintaan HTTP. Server memeriksa rute dan input, menjalankan aturan peminjaman, lalu mengembalikan JSON. Input salah menghasilkan 400, buku atau rute yang tidak ditemukan menghasilkan 404, metode yang keliru menghasilkan 405, dan status peminjaman yang bertentangan menghasilkan 409. Kesalahan tak terduga dicatat di server dan menghasilkan 500.

## Penerapan materi pemrograman

- `library.py` memakai dictionary yang mengindeks buku berdasarkan ID, list untuk respons katalog, dan perulangan untuk membentuk daftar serta menghitung ketersediaan.
- `Book` menyimpan data peminjam dalam atribut privat. Metode `borrow()` dan `return_book()` memeriksa status sebelum mengubahnya.
- `ShortLoanBook` mewarisi aturan dari `Book` dan menetapkan durasi peminjaman tiga hari. Buku biasa memiliki durasi tujuh hari.
- `app.py` menangani request, validasi, percabangan rute, dan pemetaan exception ke status HTTP. `client.py` mengirim request dan menyajikan respons.

## Jalankan dengan Docker

Hentikan server lokal jika masih menggunakan port 8000. Jalankan dari direktori proyek.

```console
docker build -t kompre-perpustakaan .
docker run --rm -p 127.0.0.1:8000:8000 kompre-perpustakaan
```

Dari terminal kedua, jalankan `python client.py list`. Gunakan Ctrl+C di terminal Docker untuk menghentikan container.

## Kerangka video demo 13 menit

| Waktu | Isi |
| --- | --- |
| 0:00–1:00 | Perkenalan nama, NIM, kelas, dan fitur aplikasi. |
| 1:00–5:30 | Tunjukkan repositori publik dan `git log --oneline`. Jelaskan dictionary, perulangan, perhitungan jumlah buku, encapsulation, dan inheritance. |
| 5:30–9:00 | Peragakan request-response JSON. Pinjam buku, ulangi peminjaman untuk menunjukkan 409, lalu demonstrasikan ID yang tidak ada dan nama kosong. |
| 9:00–13:00 | Jelaskan Dockerfile, jalankan `docker build` dan `docker run` di terminal, lalu uji katalog dan peminjaman dalam container. |

Rekam layar minimal 720p dengan narasi yang jelas. Setelah video diunggah, uji tautan Google Drive dari jendela privat dan kumpulkan tautan repositori atau dokumen melalui LMS atau formulir yang ditentukan.
