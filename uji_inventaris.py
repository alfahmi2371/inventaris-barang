from services.inventaris import Inventaris
from pprint import pprint


inventaris = Inventaris()

# Pengujian 1: Tambah barang elektronik
print("\n=== TAMBAH BARANG ELEKTRONIK ===")

inventaris.tambah_barang({
    "kode": "BRG001",
    "nama": "Laptop Asus",
    "jenis": "Elektronik",
    "stok": 10,
    "harga": 5000000,
    "stok_minimum": 3,
    "lokasi": "Gudang A",
    "garansi_bulan": 24
})

# Pengujian 2: Tambah barang non-elektronik
print("\n=== TAMBAH BARANG NON-ELEKTRONIK ===")

inventaris.tambah_barang({
    "kode": "BRG002",
    "nama": "Kertas A4",
    "jenis": "NonElektronik",
    "kategori": "ATK",
    "stok": 40,
    "harga": 55000,
    "stok_minimum": 5,
    "lokasi": "Gudang B",
    "satuan": "Rim"
})

# Pengujian 3: Tampilkan seluruh barang
print("\n=== DAFTAR BARANG ===")
pprint(inventaris.semua_barang())

# Pengujian 4: Pencarian
print("\n=== PENCARIAN LAPTOP ===")
pprint(inventaris.cari_barang("Laptop"))

# Pengujian 5: Tambah stok
print("\n=== TAMBAH STOK ===")
pprint(inventaris.tambah_stok(1, 5))

# Pengujian 6: Kurangi stok
print("\n=== KURANGI STOK ===")
pprint(inventaris.kurangi_stok(1, 13))

# Pengujian 7: Ubah data
print("\n=== UBAH DATA BARANG ===")
pprint(inventaris.ubah_barang(2, {
    "harga": 60000
}))

# Pengujian 8: Ringkasan dashboard
print("\n=== RINGKASAN INVENTARIS ===")
pprint(inventaris.ringkasan())

# Pengujian 9: Penanganan error
print("\n=== PENGUJIAN ERROR ===")

try:
    inventaris.kurangi_stok(1, 100)
except ValueError as error:
    print("Error berhasil ditangani:", error)

# Pengujian 10: Hapus barang
print("\n=== HAPUS BARANG ===")
pprint(inventaris.hapus_barang(2))

# Hasil akhir
print("\n=== DATA AKHIR ===")
pprint(inventaris.semua_barang())

print("\nSeluruh pengujian selesai.")