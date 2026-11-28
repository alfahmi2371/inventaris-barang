import unittest

from models.barang import (
    Barang,
    BarangElektronik,
    BarangNonElektronik
)


class TestBarang(unittest.TestCase):

    def setUp(self):
        self.barang = Barang(
            1,
            "BRG001",
            "Laptop Asus",
            "Elektronik",
            10,
            5000000,
            3,
            "Gudang A"
        )

    def test_pembuatan_objek(self):
        self.assertEqual(self.barang.nama, "Laptop Asus")
        self.assertEqual(self.barang.stok, 10)

    def test_total_nilai(self):
        self.assertEqual(
            self.barang.hitung_total_nilai(),
            50000000
        )

    def test_status_tersedia(self):
        self.assertEqual(
            self.barang.status_stok(),
            "Tersedia"
        )

    def test_status_menipis(self):
        self.barang.stok = 2

        self.assertEqual(
            self.barang.status_stok(),
            "Menipis"
        )

    def test_status_habis(self):
        self.barang.stok = 0

        self.assertEqual(
            self.barang.status_stok(),
            "Habis"
        )

    def test_status_tidak_aktif(self):
        self.barang.aktif = False

        self.assertEqual(
            self.barang.status_stok(),
            "Tidak Aktif"
        )

    def test_tambah_stok(self):
        self.barang.tambah_stok(5)

        self.assertEqual(self.barang.stok, 15)

    def test_kurangi_stok(self):
        self.barang.kurangi_stok(3)

        self.assertEqual(self.barang.stok, 7)

    def test_stok_negatif(self):
        with self.assertRaises(ValueError):
            self.barang.stok = -5

    def test_harga_negatif(self):
        with self.assertRaises(ValueError):
            self.barang.harga = -1000

    def test_stok_tidak_mencukupi(self):
        with self.assertRaises(ValueError):
            self.barang.kurangi_stok(100)

        self.assertEqual(self.barang.stok, 10)

    def test_jumlah_stok_tidak_valid(self):
        with self.assertRaises(ValueError):
            self.barang.tambah_stok(0)

    def test_konversi_dictionary(self):
        data = self.barang.to_dict()

        self.assertIsInstance(data, dict)
        self.assertEqual(data["kode"], "BRG001")
        self.assertEqual(data["total_nilai"], 50000000)

    def test_inheritance_elektronik(self):
        barang = BarangElektronik(
            1, "BRG001", "Laptop Asus",
            10, 5000000, 3, "Gudang A", 24
        )

        self.assertIsInstance(barang, Barang)
        self.assertEqual(barang.garansi_bulan, 24)

    def test_inheritance_nonelektronik(self):
        barang = BarangNonElektronik(
            2, "BRG002", "Kertas A4", "ATK",
            40, 55000, 5, "Gudang B", "Rim"
        )

        self.assertIsInstance(barang, Barang)
        self.assertEqual(barang.satuan, "Rim")

    def test_polymorphism(self):
        elektronik = BarangElektronik(
            1, "BRG001", "Laptop Asus",
            10, 5000000, 3, "Gudang A", 24
        )

        nonelektronik = BarangNonElektronik(
            2, "BRG002", "Kertas A4", "ATK",
            40, 55000, 5, "Gudang B", "Rim"
        )

        self.assertEqual(
            elektronik.informasi_barang(),
            "Laptop Asus - Garansi 24 bulan"
        )

        self.assertEqual(
            nonelektronik.informasi_barang(),
            "Kertas A4 - Satuan Rim"
        )


if __name__ == "__main__":
    unittest.main()