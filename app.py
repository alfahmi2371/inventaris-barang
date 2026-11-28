from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException
from services.inventaris import Inventaris


app = Flask(__name__)

inventaris = Inventaris()


# ==========================================
# FORMAT RESPONS JSON
# ==========================================

def respons_sukses(data, pesan, status=200):
    return jsonify({
        "success": True,
        "message": pesan,
        "data": data
    }), status


def respons_error(pesan, status=400):
    return jsonify({
        "success": False,
        "message": pesan,
        "status_code": status
    }), status


# ==========================================
# VALIDASI REQUEST JSON
# ==========================================

def ambil_data_json():
    if not request.is_json:
        return_error = "Content-Type harus application/json."
        from werkzeug.exceptions import UnsupportedMediaType
        raise UnsupportedMediaType(return_error)

    data = request.get_json()

    if not isinstance(data, dict):
        raise ValueError(
            "Data harus berupa objek JSON."
        )

    if not data:
        raise ValueError(
            "Data JSON tidak boleh kosong."
        )

    return data


# ==========================================
# HALAMAN UTAMA
# ==========================================

@app.route("/")
def home():
    return jsonify({
        "aplikasi": "Sistem Manajemen Inventaris Barang",
        "versi": "1.0.0",
        "status": "Server berjalan",
        "endpoint": "/api/barang"
    })


# ==========================================
# HEALTH CHECK
# ==========================================

@app.route("/api/health", methods=["GET"])
def health_check():
    return respons_sukses(
        {"status": "online"},
        "Server berjalan dengan baik."
    )


# ==========================================
# GET: DAFTAR DAN PENCARIAN BARANG
# ==========================================

@app.route("/api/barang", methods=["GET"])
def get_barang():
    kata_kunci = request.args.get("q")

    if kata_kunci is not None:
        data = inventaris.cari_barang(kata_kunci)
    else:
        data = inventaris.semua_barang()

    return respons_sukses(
        data,
        "Data barang berhasil ditampilkan."
    )


# ==========================================
# GET: DETAIL BARANG
# ==========================================

@app.route("/api/barang/<int:id_barang>", methods=["GET"])
def get_detail_barang(id_barang):
    data = inventaris.detail_barang(id_barang)

    return respons_sukses(
        data,
        "Detail barang berhasil ditampilkan."
    )


# ==========================================
# POST: MENAMBAHKAN BARANG
# ==========================================

@app.route("/api/barang", methods=["POST"])
def post_barang():
    data = ambil_data_json()

    hasil = inventaris.tambah_barang(data)

    return respons_sukses(
        hasil,
        "Barang berhasil ditambahkan.",
        201
    )


# ==========================================
# PUT: MENGUBAH DATA BARANG
# ==========================================

@app.route("/api/barang/<int:id_barang>", methods=["PUT"])
def put_barang(id_barang):
    data = ambil_data_json()

    hasil = inventaris.ubah_barang(
        id_barang, data
    )

    return respons_sukses(
        hasil,
        "Data barang berhasil diperbarui."
    )


# ==========================================
# DELETE: MENGHAPUS BARANG
# ==========================================

@app.route("/api/barang/<int:id_barang>", methods=["DELETE"])
def delete_barang(id_barang):
    hasil = inventaris.hapus_barang(id_barang)

    return respons_sukses(
        hasil,
        "Barang berhasil dihapus."
    )


# ==========================================
# PATCH: MENAMBAHKAN STOK
# ==========================================

@app.route(
    "/api/barang/<int:id_barang>/stok/tambah",
    methods=["PATCH"]
)
def patch_tambah_stok(id_barang):
    data = ambil_data_json()

    jumlah = data.get("jumlah")

    hasil = inventaris.tambah_stok(
        id_barang, jumlah
    )

    return respons_sukses(
        hasil,
        "Stok barang berhasil ditambahkan."
    )


# ==========================================
# PATCH: MENGURANGI STOK
# ==========================================

@app.route(
    "/api/barang/<int:id_barang>/stok/kurangi",
    methods=["PATCH"]
)
def patch_kurangi_stok(id_barang):
    data = ambil_data_json()

    jumlah = data.get("jumlah")

    hasil = inventaris.kurangi_stok(
        id_barang, jumlah
    )

    return respons_sukses(
        hasil,
        "Stok barang berhasil dikurangi."
    )


# ==========================================
# GET: RINGKASAN INVENTARIS
# ==========================================

@app.route("/api/ringkasan", methods=["GET"])
def get_ringkasan():
    hasil = inventaris.ringkasan()

    return respons_sukses(
        hasil,
        "Ringkasan inventaris berhasil ditampilkan."
    )


# ==========================================
# ERROR HANDLING
# ==========================================

# Menangani kesalahan validasi data
@app.errorhandler(ValueError)
def handle_value_error(error):
    return respons_error(str(error), 400)


# Menangani barang yang tidak ditemukan
@app.errorhandler(LookupError)
def handle_lookup_error(error):
    return respons_error(str(error), 404)


# Menangani kesalahan HTTP
@app.errorhandler(HTTPException)
def handle_http_error(error):
    daftar_pesan = {
        400: "Permintaan atau format JSON tidak valid.",
        404: "Endpoint tidak ditemukan.",
        405: "Method HTTP tidak diizinkan.",
        415: "Content-Type harus application/json.",
        500: "Terjadi kesalahan internal server."
    }

    pesan = daftar_pesan.get(
        error.code,
        error.description
    )

    response = error.get_response()

    response.data = app.json.dumps({
        "success": False,
        "message": pesan,
        "status_code": error.code
    })

    response.content_type = "application/json"

    return response


# Menangani kesalahan yang tidak terduga
@app.errorhandler(Exception)
def handle_unexpected_error(error):
    app.logger.exception(
        "Terjadi kesalahan internal pada aplikasi."
    )

    return respons_error(
        "Terjadi kesalahan internal server.",
        500
    )


# ==========================================
# MENJALANKAN SERVER
# ==========================================

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )