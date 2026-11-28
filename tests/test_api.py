import unittest

from unittest.mock import patch
from app import app
from services.inventaris import Inventaris


class TestAPI(unittest.TestCase):

    def setUp(self):
        self.patcher = patch(
            "app.inventaris",
            new=Inventaris()
        )

        self.patcher.start()
        self.addCleanup(self.patcher.stop)

        self.client = app.test_client()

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

    def tambah_data(self):
        return self.client.post(
            "/api/barang",
            json=self.data
        )

    def test_home(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

    def test_health(self):
        response = self.client.get("/api/health")

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.get_json()["success"])

    def test_get_barang(self):
        response = self.client.get("/api/barang")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["data"], [])

    def test_post_barang(self):
        response = self.tambah_data()

        self.assertEqual(response.status_code, 201)
        self.assertTrue(response.get_json()["success"])

    def test_get_detail(self):
        self.tambah_data()

        response = self.client.get("/api/barang/1")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json()["data"]["nama"],
            "Laptop Asus"
        )

    def test_pencarian(self):
        self.tambah_data()

        response = self.client.get(
            "/api/barang?q=laptop"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            len(response.get_json()["data"]),
            1
        )

    def test_put_barang(self):
        self.tambah_data()

        response = self.client.put(
            "/api/barang/1",
            json={"harga": 6000000}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json()["data"]["harga"],
            6000000
        )

    def test_delete_barang(self):
        self.tambah_data()

        response = self.client.delete("/api/barang/1")

        self.assertEqual(response.status_code, 200)

        response_detail = self.client.get("/api/barang/1")

        self.assertEqual(
            response_detail.status_code,
            404
        )

    def test_patch_tambah_stok(self):
        self.tambah_data()

        response = self.client.patch(
            "/api/barang/1/stok/tambah",
            json={"jumlah": 5}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json()["data"]["stok"],
            15
        )

    def test_patch_kurangi_stok(self):
        self.tambah_data()

        response = self.client.patch(
            "/api/barang/1/stok/kurangi",
            json={"jumlah": 8}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json()["data"]["stok"],
            2
        )

    def test_ringkasan(self):
        self.tambah_data()

        response = self.client.get("/api/ringkasan")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json()["data"]["total_jenis"],
            1
        )

    def test_json_kosong(self):
        response = self.client.post(
            "/api/barang",
            json={}
        )

        self.assertEqual(response.status_code, 400)

    def test_kode_duplikat(self):
        self.tambah_data()
        response = self.tambah_data()

        self.assertEqual(response.status_code, 400)

    def test_stok_negatif(self):
        self.data["stok"] = -10

        response = self.tambah_data()

        self.assertEqual(response.status_code, 400)

    def test_harga_tidak_valid(self):
        self.data["harga"] = "lima juta"

        response = self.tambah_data()

        self.assertEqual(response.status_code, 400)

    def test_stok_tidak_mencukupi(self):
        self.tambah_data()

        response = self.client.patch(
            "/api/barang/1/stok/kurangi",
            json={"jumlah": 100}
        )

        self.assertEqual(response.status_code, 400)

    def test_barang_tidak_ditemukan(self):
        response = self.client.get("/api/barang/999")

        self.assertEqual(response.status_code, 404)

    def test_endpoint_tidak_ditemukan(self):
        response = self.client.get("/api/tidak-ada")

        self.assertEqual(response.status_code, 404)

    def test_method_tidak_diizinkan(self):
        response = self.client.delete("/api/health")

        self.assertEqual(response.status_code, 405)

    def test_content_type_salah(self):
        response = self.client.post(
            "/api/barang",
            data="Data barang",
            content_type="text/plain"
        )

        self.assertEqual(response.status_code, 415)

    def test_json_tidak_valid(self):
        response = self.client.post(
            "/api/barang",
            data='{"stok": 10,}',
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()