# Sistem Manajemen Inventaris Barang

## 1. Identitas Mahasiswa

- Nama: [Al Fahni]
- NIM: [2371020002]
- Kelompok kompre: [2 dua]
- Program Studi: Sistem Informasi

## 2. Deskripsi Proyek

Sistem Manajemen Inventaris Barang merupakan aplikasi berbasis
web yang dikembangkan untuk membantu pengelolaan data barang,
persediaan, harga, lokasi penyimpanan, dan nilai inventaris
secara sistematis.

Aplikasi ini mengimplementasikan fundamental pemrograman,
Object-Oriented Programming (OOP), arsitektur Client-Server,
REST API, pertukaran data JSON, Error Handling, Automated
Testing, serta Containerization menggunakan Docker.

## 3. Tujuan Pengembangan

- Menerapkan fundamental pemrograman Python.
- Mengimplementasikan prinsip Object-Oriented Programming.
- Membangun REST API dengan arsitektur Client-Server.
- Menerapkan validasi input dan Error Handling.
- Mengembangkan antarmuka website yang responsif.
- Mengimplementasikan pengujian otomatis.
- Menjalankan aplikasi menggunakan Docker Container.

## 4. Fitur Aplikasi

- Dashboard statistik inventaris.
- Menambahkan data barang.
- Menampilkan daftar dan detail barang.
- Mengubah data barang.
- Menghapus data barang.
- Pencarian berdasarkan kata kunci.
- Filter kategori dan status barang.
- Penambahan dan pengurangan stok.
- Peringatan stok menipis dan stok habis.
- Perhitungan total nilai inventaris.
- Validasi kode barang duplikat.
- Notifikasi keberhasilan dan kesalahan.
- Antarmuka responsif.
- Monitoring status server.

## 5. Teknologi yang Digunakan

| Teknologi | Fungsi |
|---|---|
| Python 3.13 | Bahasa pemrograman utama |
| Flask | Backend dan REST API |
| HTML | Struktur antarmuka |
| CSS | Desain antarmuka |
| JavaScript | Interaksi pengguna dan Fetch API |
| JSON | Format pertukaran data |
| Unittest | Pengujian otomatis |
| Postman | Pengujian REST API |
| Git | Version control |
| GitHub | Repositori proyek |
| Docker | Containerization |

## 6. Struktur Proyek

```text
inventaris-barang/
├── models/
│   ├── __init__.py
│   └── barang.py
├── services/
│   ├── __init__.py
│   └── inventaris.py
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
├── templates/
│   └── index.html
├── tests/
│   ├── test_barang.py
│   ├── test_inventaris.py
│   ├── test_api.py
│   └── test_error.py
├── .dockerignore
├── .gitignore
├── app.py
├── Dockerfile
├── requirements.txt
├── uji_inventaris.py
└── README.md
```

## 7. Arsitektur Sistem

```mermaid
flowchart TD
    A[Pengguna / Browser] --> B[Frontend HTML CSS JavaScript]
    B -->|HTTP Request| C[REST API Flask]
    C -->|JSON Response| B
    D[Postman] -->|HTTP Request| C
    C --> E[Service Inventaris]
    E --> F[Model Barang dan OOP]
    E --> G[Penyimpanan List]
```

Aplikasi menggunakan arsitektur Client-Server. Frontend
mengirimkan HTTP Request melalui Fetch API kepada backend
Flask. Backend memproses permintaan menggunakan class
Inventaris dan model Barang, kemudian mengembalikan
respons dalam format JSON.

## 8. Implementasi Fundamental Pemrograman

- Variabel dan tipe data String, Integer, dan Boolean.
- Operator aritmatika, perbandingan, dan logika.
- Percabangan if, elif, dan else.
- Perulangan for.
- Function dan method.
- Struktur data List dan Dictionary.
- Modularitas kode.

## 9. Implementasi Object-Oriented Programming

### Encapsulation

Diterapkan melalui atribut private:

- __stok
- __harga
- __stok_minimum

Akses dan perubahan atribut dilakukan melalui property
dan setter yang dilengkapi validasi.

### Inheritance

Class BarangElektronik dan BarangNonElektronik merupakan
class turunan dari class Barang.

### Polymorphism

Diterapkan melalui method overriding pada:

- informasi_barang()
- to_dict()

Setiap class turunan menghasilkan informasi sesuai
karakteristik jenis barang.

## 10. REST API Endpoints

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | /api/health | Memeriksa status server |
| GET | /api/barang | Menampilkan seluruh barang |
| GET | /api/barang/{id} | Menampilkan detail barang |
| GET | /api/barang?q=laptop | Mencari barang |
| POST | /api/barang | Menambahkan barang |
| PUT | /api/barang/{id} | Mengubah data barang |
| DELETE | /api/barang/{id} | Menghapus barang |
| PATCH | /api/barang/{id}/stok/tambah | Menambah stok |
| PATCH | /api/barang/{id}/stok/kurangi | Mengurangi stok |
| GET | /api/ringkasan | Menampilkan statistik |

## 11. Error Handling

| Status Code | Keterangan |
|---|---|
| 200 OK | Permintaan berhasil |
| 201 Created | Data berhasil dibuat |
| 400 Bad Request | Input tidak valid |
| 404 Not Found | Barang atau endpoint tidak ditemukan |
| 405 Method Not Allowed | Method tidak diizinkan |
| 415 Unsupported Media Type | Format data tidak didukung |
| 500 Internal Server Error | Kesalahan internal server |

Validasi diterapkan untuk menangani input kosong,
stok negatif, harga tidak valid, kode barang duplikat,
stok tidak mencukupi, serta kesalahan format JSON.

## 12. Menjalankan Aplikasi Secara Lokal

Clone repositori:

```bash
git clone https://github.com/alfahmi2371/inventaris-barang.git
cd inventaris-barang
```

Buat Virtual Environment:

```bash
python -m venv .venv
```

Aktifkan Virtual Environment pada Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instal dependensi:

```bash
python -m pip install -r requirements.txt
```

Jalankan aplikasi:

```bash
python app.py
```

Buka browser:

http://127.0.0.1:5000

## 13. Menjalankan Aplikasi Menggunakan Docker

Build Docker Image:

```bash
docker build -t inventaris-barang:1.0 .
```

Jalankan Docker Container:

```bash
docker run -d --name inventaris-container -p 127.0.0.1:5000:5000 inventaris-barang:1.0
```

Periksa container:

```bash
docker ps
```

Periksa log aplikasi:

```bash
docker logs inventaris-container
```

Akses aplikasi:

http://127.0.0.1:5000

Menghentikan container:

```bash
docker stop inventaris-container
```

Menjalankan kembali container:

```bash
docker start inventaris-container
```

## 14. Pengujian Aplikasi

Pengujian manual dilakukan menggunakan terminal Python,
Postman, dan antarmuka website.

Pengujian otomatis menggunakan unittest dengan cakupan:

| File | Jumlah Skenario |
|---|---:|
| test_barang.py | 16 |
| test_inventaris.py | 14 |
| test_api.py | 21 |
| test_error.py | 1 |
| Total | 52 |

Menjalankan pengujian lokal:

```bash
python -m unittest discover -s tests -v
```

Menjalankan pengujian di dalam Docker:

```bash
docker exec inventaris-container python -m unittest discover -s tests -v
```

## 15. Batasan Sistem

- Data disimpan sementara menggunakan struktur data List.
- Data akan hilang ketika proses aplikasi dihentikan.
- Belum menggunakan database permanen.
- Belum menerapkan autentikasi pengguna.
- Flask Development Server digunakan untuk demonstrasi lokal.
- Aplikasi belum ditujukan untuk deployment produksi.

## 16. Repositori GitHub

https://github.com/alfahmi2371/inventaris-barang

## 17. Video Tutorial

Link Google Drive:

[https://drive.google.com/file/d/1NGPLfcj1AwWS1aP_LrOIK_amtlJUMx1g/view?usp=sharing]

## 18. Kesimpulan

Sistem Manajemen Inventaris Barang mengintegrasikan
fundamental pemrograman, Object-Oriented Programming,
REST API, Error Handling, antarmuka website, Automated
Testing, serta Containerization menggunakan Docker dalam
satu proyek perangkat lunak fungsional.

---

Sistem Manajemen Inventaris Barang | 2026
