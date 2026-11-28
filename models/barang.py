# ==================================================
# PARENT CLASS: BARANG
# ==================================================

class Barang:
    def __init__(
        self,
        id_barang: int,
        kode: str,
        nama: str,
        kategori: str,
        stok: int,
        harga: int,
        stok_minimum: int,
        lokasi: str,
        aktif: bool = True
    ):
        self.id_barang = id_barang
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.lokasi = lokasi
        self.aktif = aktif

        # Atribut private (Encapsulation)
        self.__stok = 0
        self.__harga = 0
        self.__stok_minimum = 0

        self.stok = stok
        self.harga = harga
        self.stok_minimum = stok_minimum

    # Getter stok
    @property
    def stok(self):
        return self.__stok

    # Setter stok
    @stok.setter
    def stok(self, nilai):
        if type(nilai) is not int or nilai < 0:
            raise ValueError(
                "Stok harus berupa bilangan bulat nonnegatif."
            )
        self.__stok = nilai

    # Getter harga
    @property
    def harga(self):
        return self.__harga

    # Setter harga
    @harga.setter
    def harga(self, nilai):
        if type(nilai) is not int or nilai < 0:
            raise ValueError(
                "Harga harus berupa bilangan bulat nonnegatif."
            )
        self.__harga = nilai

    # Getter stok minimum
    @property
    def stok_minimum(self):
        return self.__stok_minimum

    # Setter stok minimum
    @stok_minimum.setter
    def stok_minimum(self, nilai):
        if type(nilai) is not int or nilai < 0:
            raise ValueError("Stok minimum tidak valid.")
        self.__stok_minimum = nilai

    # Menghitung total nilai barang
    def hitung_total_nilai(self):
        return self.__stok * self.__harga

    # Menentukan status ketersediaan stok
    def status_stok(self):
        if not self.aktif:
            return "Tidak Aktif"
        elif self.__stok == 0:
            return "Habis"
        elif self.__stok <= self.__stok_minimum:
            return "Menipis"
        else:
            return "Tersedia"

    # Menambahkan stok barang
    def tambah_stok(self, jumlah):
        if type(jumlah) is not int or jumlah <= 0:
            raise ValueError(
                "Jumlah tambahan stok harus lebih dari 0."
            )

        self.stok += jumlah

    # Mengurangi stok barang
    def kurangi_stok(self, jumlah):
        if type(jumlah) is not int or jumlah <= 0:
            raise ValueError(
                "Jumlah pengurangan stok harus lebih dari 0."
            )

        if jumlah > self.__stok:
            raise ValueError("Stok barang tidak mencukupi.")

        self.stok -= jumlah

    # Informasi umum barang
    def informasi_barang(self):
        return f"{self.nama} - Kategori {self.kategori}"

    # Mengubah objek menjadi Dictionary
    def to_dict(self):
        return {
            "id": self.id_barang,
            "kode": self.kode,
            "nama": self.nama,
            "kategori": self.kategori,
            "stok": self.__stok,
            "harga": self.__harga,
            "stok_minimum": self.__stok_minimum,
            "lokasi": self.lokasi,
            "aktif": self.aktif,
            "total_nilai": self.hitung_total_nilai(),
            "status": self.status_stok()
        }


# ==================================================
# CHILD CLASS: BARANG ELEKTRONIK
# Inheritance dan Polymorphism
# ==================================================

class BarangElektronik(Barang):
    def __init__(
        self,
        id_barang,
        kode,
        nama,
        stok,
        harga,
        stok_minimum,
        lokasi,
        garansi_bulan,
        aktif=True
    ):
        super().__init__(
            id_barang,
            kode,
            nama,
            "Elektronik",
            stok,
            harga,
            stok_minimum,
            lokasi,
            aktif
        )

        if type(garansi_bulan) is not int or garansi_bulan < 0:
            raise ValueError("Masa garansi tidak valid.")

        self.garansi_bulan = garansi_bulan

    # Method overriding (Polymorphism)
    def informasi_barang(self):
        return f"{self.nama} - Garansi {self.garansi_bulan} bulan"

    # Menambahkan atribut khusus barang elektronik
    def to_dict(self):
        data = super().to_dict()

        data["jenis"] = "Elektronik"
        data["garansi_bulan"] = self.garansi_bulan

        return data


# ==================================================
# CHILD CLASS: BARANG NON-ELEKTRONIK
# Inheritance dan Polymorphism
# ==================================================

class BarangNonElektronik(Barang):
    def __init__(
        self,
        id_barang,
        kode,
        nama,
        kategori,
        stok,
        harga,
        stok_minimum,
        lokasi,
        satuan,
        aktif=True
    ):
        super().__init__(
            id_barang,
            kode,
            nama,
            kategori,
            stok,
            harga,
            stok_minimum,
            lokasi,
            aktif
        )

        if not isinstance(satuan, str) or not satuan.strip():
            raise ValueError("Satuan barang tidak boleh kosong.")

        self.satuan = satuan.strip()

    # Method overriding (Polymorphism)
    def informasi_barang(self):
        return f"{self.nama} - Satuan {self.satuan}"

    # Menambahkan atribut khusus barang non-elektronik
    def to_dict(self):
        data = super().to_dict()

        data["jenis"] = "NonElektronik"
        data["satuan"] = self.satuan

        return data