import unittest

from services.inventaris import Inventaris


class TestInventaris(unittest.TestCase):

    def setUp(self):
        self.inventaris = Inventaris()

        self.data = {
            "kode": "BRG001",
            "nama": "Laptop Asus",
            "jenis": "Elektronik",
            "stok": 10,
            "harga": 5000000,
            "stok_minimum": 3,
            "lokasi": "Gudang A",
            "garansi_bulan": 24
        }

    def test_tambah_barang(self):
        hasil = self.inventaris.tambah_barang(self.data)

        self.assertEqual(hasil["id"], 1)
        self.assertEqual(hasil["nama"], "Laptop Asus")

    def test_semua_barang(self):
        self.inventaris.tambah_barang(self.data)

        self.assertEqual(
            len(self.inventaris.semua_barang()),
            1
        )

    def test_detail_barang(self):
        self.inventaris.tambah_barang(self.data)

        hasil = self.inventaris.detail_barang(1)

        self.assertEqual(hasil["kode"], "BRG001")

    def test_pencarian_barang(self):
        self.inventaris.tambah_barang(self.data)

        hasil = self.inventaris.cari_barang("laptop")

        self.assertEqual(len(hasil), 1)

    def test_pencarian_tidak_ditemukan(self):
        self.inventaris.tambah_barang(self.data)

        hasil = self.inventaris.cari_barang("printer")

        self.assertEqual(len(hasil), 0)

    def test_ubah_barang(self):
        self.inventaris.tambah_barang(self.data)

        hasil = self.inventaris.ubah_barang(
            1, {"harga": 6000000}
        )

        self.assertEqual(hasil["harga"], 6000000)

    def test_hapus_barang(self):
        self.inventaris.tambah_barang(self.data)
        self.inventaris.hapus_barang(1)

        self.assertEqual(
            len(self.inventaris.semua_barang()),
            0
        )

    def test_tambah_stok(self):
        self.inventaris.tambah_barang(self.data)

        hasil = self.inventaris.tambah_stok(1, 5)

        self.assertEqual(hasil["stok"], 15)

    def test_kurangi_stok(self):
        self.inventaris.tambah_barang(self.data)

        hasil = self.inventaris.kurangi_stok(1, 8)

        self.assertEqual(hasil["stok"], 2)
        self.assertEqual(hasil["status"], "Menipis")

    def test_ringkasan(self):
        self.inventaris.tambah_barang(self.data)

        hasil = self.inventaris.ringkasan()

        self.assertEqual(hasil["total_jenis"], 1)
        self.assertEqual(hasil["total_stok"], 10)
        self.assertEqual(hasil["total_nilai"], 50000000)

    def test_kode_duplikat(self):
        self.inventaris.tambah_barang(self.data)

        with self.assertRaises(ValueError):
            self.inventaris.tambah_barang(self.data)

    def test_nama_kosong(self):
        self.data["nama"] = ""

        with self.assertRaises(ValueError):
            self.inventaris.tambah_barang(self.data)

    def test_barang_tidak_ditemukan(self):
        with self.assertRaises(LookupError):
            self.inventaris.detail_barang(999)

    def test_jenis_tidak_valid(self):
        self.data["jenis"] = "TidakValid"

        with self.assertRaises(ValueError):
            self.inventaris.tambah_barang(self.data)


if __name__ == "__main__":
    unittest.main()