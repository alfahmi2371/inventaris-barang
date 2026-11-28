import unittest
from unittest.mock import patch
from app import app


class TestErrorHandling(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_internal_server_error(self):

        with patch(
            "app.inventaris.semua_barang",
            side_effect=RuntimeError("Simulasi error server")
        ):
            response = self.client.get("/api/barang")

        data = response.get_json()

        self.assertEqual(response.status_code, 500)
        self.assertFalse(data["success"])
        self.assertEqual(data["status_code"], 500)

        print("\n=== PENGUJIAN HTTP 500 ===")
        print("Status Code:", response.status_code)
        print("Response:", data)
        print("Error internal berhasil ditangani.")


if __name__ == "__main__":
    unittest.main()