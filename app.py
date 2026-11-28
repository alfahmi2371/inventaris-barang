from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Sistem Manajemen Inventaris Barang berhasil dijalankan!"


if __name__ == "__main__":
    app.run(debug=True)