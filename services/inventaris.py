from models.barang import (
    Barang,
    BarangElektronik,
    BarangNonElektronik
)


class Inventaris:
    def __init__(self):
        # List untuk menyimpan objek barang
        self.__daftar_barang = []

        # ID otomatis
        self.__next_id = 1

    # ==========================================
    # VALIDASI DATA
    # ==========================================

    def validasi_teks(self, nilai, nama_field):
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError(
                f"{nama_field} tidak boleh kosong."
            )

        return nilai.strip()

    def validasi_kode(self, kode, id_barang=None):
        for barang in self.__daftar_barang:
            if (
                barang.kode.lower() == kode.lower()
                and barang.id_barang != id_barang
            ):
                raise ValueError(
                    "Kode barang sudah digunakan."
                )

    # ==========================================
    # MEMBUAT OBJEK BARANG
    # ==========================================

    def buat_objek(self, id_barang, data):
        if not isinstance(data, dict):
            raise ValueError("Data harus berupa Dictionary.")

        kode = self.validasi_teks(
            data.get("kode"), "Kode barang"
        ).upper()

        nama = self.validasi_teks(
            data.get("nama"), "Nama barang"
        )

        lokasi = self.validasi_teks(
            data.get("lokasi"), "Lokasi"
        )

        jenis = self.validasi_teks(
            data.get("jenis"), "Jenis barang"
        ).lower()

        stok = data.get("stok")
        harga = data.get("harga")
        stok_minimum = data.get("stok_minimum", 3)
        aktif = data.get("aktif", True)

        if type(aktif) is not bool:
            raise ValueError(
                "Status aktif harus berupa Boolean."
            )

        if jenis == "elektronik":
            return BarangElektronik(
                id_barang=id_barang,
                kode=kode,
                nama=nama,
                stok=stok,
                harga=harga,
                stok_minimum=stok_minimum,
                lokasi=lokasi,
                garansi_bulan=data.get("garansi_bulan", 0),
                aktif=aktif
            )

        elif jenis == "nonelektronik":
            kategori = self.validasi_teks(
                data.get("kategori"), "Kategori"
            )

            if kategori.lower() == "elektronik":
                raise ValueError(
                    "Kategori tidak sesuai dengan jenis barang."
                )

            return BarangNonElektronik(
                id_barang=id_barang,
                kode=kode,
                nama=nama,
                kategori=kategori,
                stok=stok,
                harga=harga,
                stok_minimum=stok_minimum,
                lokasi=lokasi,
                satuan=data.get("satuan", "Unit"),
                aktif=aktif
            )

        else:
            raise ValueError(
                "Jenis barang harus Elektronik atau NonElektronik."
            )

    # ==========================================
    # CREATE: MENAMBAHKAN BARANG
    # ==========================================

    def tambah_barang(self, data):
        barang = self.buat_objek(
            self.__next_id, data
        )

        self.validasi_kode(barang.kode)

        self.__daftar_barang.append(barang)
        self.__next_id += 1

        return barang.to_dict()

    # ==========================================
    # READ: MENAMPILKAN BARANG
    # ==========================================

    def semua_barang(self):
        hasil = []

        for barang in self.__daftar_barang:
            hasil.append(barang.to_dict())

        return hasil

    def cari_berdasarkan_id(self, id_barang):
        for barang in self.__daftar_barang:
            if barang.id_barang == id_barang:
                return barang

        raise LookupError("Barang tidak ditemukan.")

    def detail_barang(self, id_barang):
        barang = self.cari_berdasarkan_id(id_barang)

        return barang.to_dict()

    # ==========================================
    # SEARCH: MENCARI BARANG
    # ==========================================

    def cari_barang(self, kata_kunci):
        kata_kunci = self.validasi_teks(
            kata_kunci, "Kata kunci"
        ).lower()

        hasil = []

        for barang in self.__daftar_barang:
            if (
                kata_kunci in barang.nama.lower()
                or kata_kunci in barang.kode.lower()
                or kata_kunci in barang.kategori.lower()
                or kata_kunci in barang.lokasi.lower()
            ):
                hasil.append(barang.to_dict())

        return hasil

    # ==========================================
    # UPDATE: MENGUBAH DATA BARANG
    # ==========================================

    def ubah_barang(self, id_barang, data):
        if not isinstance(data, dict):
            raise ValueError("Data perubahan tidak valid.")

        barang_lama = self.cari_berdasarkan_id(
            id_barang
        )

        data_baru = barang_lama.to_dict()
        data_baru.update(data)

        barang_baru = self.buat_objek(
            id_barang, data_baru
        )

        self.validasi_kode(
            barang_baru.kode, id_barang
        )

        indeks = self.__daftar_barang.index(
            barang_lama
        )

        self.__daftar_barang[indeks] = barang_baru

        return barang_baru.to_dict()

    # ==========================================
    # DELETE: MENGHAPUS BARANG
    # ==========================================

    def hapus_barang(self, id_barang):
        barang = self.cari_berdasarkan_id(
            id_barang
        )

        self.__daftar_barang.remove(barang)

        return {
            "pesan": "Barang berhasil dihapus.",
            "id": id_barang
        }

    # ==========================================
    # MANAJEMEN STOK
    # ==========================================

    def tambah_stok(self, id_barang, jumlah):
        barang = self.cari_berdasarkan_id(
            id_barang
        )

        barang.tambah_stok(jumlah)

        return barang.to_dict()

    def kurangi_stok(self, id_barang, jumlah):
        barang = self.cari_berdasarkan_id(
            id_barang
        )

        barang.kurangi_stok(jumlah)

        return barang.to_dict()

    # ==========================================
    # RINGKASAN DASHBOARD
    # ==========================================

    def ringkasan(self):
        total_jenis = len(self.__daftar_barang)

        total_stok = 0
        total_nilai = 0
        stok_menipis = 0
        stok_habis = 0
        barang_aktif = 0

        for barang in self.__daftar_barang:
            total_stok += barang.stok
            total_nilai += barang.hitung_total_nilai()

            if barang.aktif:
                barang_aktif += 1

            if barang.status_stok() == "Menipis":
                stok_menipis += 1

            elif barang.status_stok() == "Habis":
                stok_habis += 1

        return {
            "total_jenis": total_jenis,
            "total_stok": total_stok,
            "total_nilai": total_nilai,
            "stok_menipis": stok_menipis,
            "stok_habis": stok_habis,
            "barang_aktif": barang_aktif
        }