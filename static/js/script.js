// ==========================================
// KONFIGURASI DAN VARIABEL
// ==========================================

const API = "/api";

let daftarBarang = [];
let halamanAktif = "dashboard";
let timerNotifikasi;

const el = (id) => document.getElementById(id);


// ==========================================
// FORMAT RUPIAH
// ==========================================

function rupiah(nilai) {
    return new Intl.NumberFormat("id-ID", {
        style: "currency",
        currency: "IDR",
        maximumFractionDigits: 0
    }).format(nilai);
}


// ==========================================
// KEAMANAN OUTPUT HTML
// ==========================================

function escapeHTML(nilai) {
    return String(nilai ?? "").replace(
        /[&<>"']/g,
        karakter => ({
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;"
        })[karakter]
    );
}


// ==========================================
// INTEGRASI REST API
// ==========================================

async function apiRequest(endpoint, method = "GET", data = null) {

    const options = {
        method: method,
        headers: {
            "Accept": "application/json"
        }
    };

    if (data !== null) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(data);
    }

    let response;

    try {
        response = await fetch(API + endpoint, options);
    } catch (error) {
        throw new Error(
            "Tidak dapat terhubung dengan server Flask."
        );
    }

    let hasil;

    try {
        hasil = await response.json();
    } catch (error) {
        throw new Error("Respons server tidak valid.");
    }

    if (!response.ok || hasil.success === false) {
        throw new Error(
            hasil.message || "Terjadi kesalahan pada server."
        );
    }

    return hasil;
}


// ==========================================
// NOTIFIKASI
// ==========================================

function notifikasi(pesan, tipe = "success") {

    clearTimeout(timerNotifikasi);

    const element = el("notification");

    element.textContent = pesan;
    element.className = `notification ${tipe}`;

    timerNotifikasi = setTimeout(() => {
        element.classList.add("hidden");
    }, 5000);
}


// ==========================================
// HEALTH CHECK
// ==========================================

async function periksaServer() {

    const status = el("server-status");

    try {
        await apiRequest("/health");

        status.className = "server-status online";
        el("server-text").textContent = "Server Online";

    } catch (error) {

        status.className = "server-status offline";
        el("server-text").textContent = "Server Offline";

    }
}


// ==========================================
// MEMUAT DATA INVENTARIS
// ==========================================

async function muatData() {

    try {

        const [barang, ringkasan] = await Promise.all([
            apiRequest("/barang"),
            apiRequest("/ringkasan")
        ]);

        daftarBarang = barang.data;

        tampilkanRingkasan(ringkasan.data);
        tampilkanKategori();
        tampilkanBarang();

    } catch (error) {

        notifikasi(error.message, "error");

        el("barang-table").innerHTML = `
            <tr>
                <td colspan="10" class="empty-state">
                    Gagal memuat data inventaris.
                </td>
            </tr>
        `;

    }

    await periksaServer();
}


// ==========================================
// DASHBOARD
// ==========================================

function tampilkanRingkasan(data) {

    el("total-jenis").textContent = data.total_jenis;

    el("total-stok").textContent = data.total_stok;

    el("total-nilai").textContent =
        rupiah(data.total_nilai);

    el("stok-menipis").textContent =
        data.stok_menipis;

    el("stok-habis").textContent =
        data.stok_habis;

    el("barang-aktif").textContent =
        data.barang_aktif;
}


// ==========================================
// FILTER KATEGORI
// ==========================================

function tampilkanKategori() {

    const filter = el("filter-kategori");
    const pilihanLama = filter.value;

    const kategori = [
        ...new Set(
            daftarBarang.map(barang => barang.kategori)
        )
    ].sort();

    filter.innerHTML = "";

    filter.add(new Option("Semua Kategori", ""));

    kategori.forEach(item => {
        filter.add(new Option(item, item));
    });

    if (kategori.includes(pilihanLama)) {
        filter.value = pilihanLama;
    }
}


// ==========================================
// TAMPILKAN TABEL BARANG
// ==========================================

function tampilkanBarang() {

    const kataKunci = el("search-input")
        .value.trim().toLowerCase();

    const kategori = el("filter-kategori").value;
    const status = el("filter-status").value;

    const hasil = daftarBarang.filter(barang => {

        const teks = [
            barang.nama,
            barang.kode,
            barang.kategori,
            barang.lokasi
        ].join(" ").toLowerCase();

        const cocokPencarian = teks.includes(kataKunci);

        const cocokKategori =
            !kategori || barang.kategori === kategori;

        const cocokStatus =
            !status || barang.status === status;

        const cocokHalaman =
            halamanAktif !== "menipis" ||
            ["Menipis", "Habis"].includes(barang.status);

        return cocokPencarian &&
               cocokKategori &&
               cocokStatus &&
               cocokHalaman;

    });

    const tabel = el("barang-table");

    if (hasil.length === 0) {

        tabel.innerHTML = `
            <tr>
                <td colspan="10" class="empty-state">
                    Tidak ada barang yang ditemukan.
                </td>
            </tr>
        `;

    } else {

        tabel.innerHTML = hasil.map((barang, index) => {

            const id = Number(barang.id);

            const kelasStatus =
                barang.status.toLowerCase().replace(/\s+/g, "-");

            const detail = barang.jenis === "Elektronik"
                ? `Garansi ${barang.garansi_bulan} bulan`
                : `Satuan ${barang.satuan}`;

            return `
                <tr>

                    <td>${index + 1}</td>

                    <td>${escapeHTML(barang.kode)}</td>

                    <td>
                        <span class="item-name">
                            ${escapeHTML(barang.nama)}
                        </span>

                        <span class="item-detail">
                            ${escapeHTML(detail)}
                        </span>
                    </td>

                    <td>${escapeHTML(barang.kategori)}</td>

                    <td>${barang.stok}</td>

                    <td>${rupiah(barang.harga)}</td>

                    <td>${rupiah(barang.total_nilai)}</td>

                    <td>${escapeHTML(barang.lokasi)}</td>

                    <td>
                        <span class="status status-${escapeHTML(kelasStatus)}">
                            ${escapeHTML(barang.status)}
                        </span>
                    </td>

                    <td>

                        <div class="actions">

                            <button class="action-button"
                                    data-action="tambah"
                                    data-id="${id}"
                                    title="Tambah stok"
                                    aria-label="Tambah stok">
                                +
                            </button>

                            <button class="action-button"
                                    data-action="kurangi"
                                    data-id="${id}"
                                    title="Kurangi stok"
                                    aria-label="Kurangi stok">
                                &minus;
                            </button>

                            <button class="action-button"
                                    data-action="edit"
                                    data-id="${id}"
                                    title="Edit barang">
                                Edit
                            </button>

                            <button class="action-button delete"
                                    data-action="hapus"
                                    data-id="${id}"
                                    title="Hapus barang">
                                Hapus
                            </button>

                        </div>

                    </td>

                </tr>
            `;

        }).join("");

    }

    el("jumlah-data").textContent =
        `Menampilkan ${hasil.length} dari ${daftarBarang.length} barang`;
}


// ==========================================
// MENYESUAIKAN FORM BERDASARKAN JENIS BARANG
// ==========================================

function aturJenisBarang() {

    const elektronik =
        el("jenis").value === "Elektronik";

    el("kategori-group").classList.toggle(
        "hidden", elektronik
    );

    el("satuan-group").classList.toggle(
        "hidden", elektronik
    );

    el("garansi-group").classList.toggle(
        "hidden", !elektronik
    );

    el("kategori").required = !elektronik;
    el("satuan").required = !elektronik;
    el("garansi").required = elektronik;

}


// ==========================================
// MODAL TAMBAH BARANG
// ==========================================

function bukaTambahBarang() {

    el("barang-form").reset();

    el("barang-id").value = "";
    el("modal-title").textContent = "Tambah Barang";
    el("form-error").textContent = "";

    el("stok").value = 0;
    el("harga").value = 0;
    el("stok-minimum").value = 3;
    el("garansi").value = 0;
    el("satuan").value = "Unit";
    el("aktif").value = "true";

    aturJenisBarang();

    el("barang-modal").showModal();
}


// ==========================================
// MODAL EDIT BARANG
// ==========================================

function bukaEditBarang(id) {

    const barang = daftarBarang.find(
        item => item.id === id
    );

    if (!barang) {
        notifikasi("Barang tidak ditemukan.", "error");
        return;
    }

    el("barang-id").value = barang.id;
    el("modal-title").textContent = "Edit Barang";

    el("kode").value = barang.kode;
    el("nama").value = barang.nama;
    el("jenis").value = barang.jenis;
    el("kategori").value = barang.kategori;

    el("stok").value = barang.stok;
    el("harga").value = barang.harga;
    el("stok-minimum").value = barang.stok_minimum;

    el("lokasi").value = barang.lokasi;
    el("garansi").value = barang.garansi_bulan ?? 0;
    el("satuan").value = barang.satuan ?? "Unit";

    el("aktif").value = String(barang.aktif);

    el("form-error").textContent = "";

    aturJenisBarang();

    el("barang-modal").showModal();
}


// ==========================================
// SIMPAN BARANG (POST DAN PUT)
// ==========================================

async function simpanBarang(event) {

    event.preventDefault();

    const id = el("barang-id").value;
    const tombol = el("simpan-button");

    const data = {
        kode: el("kode").value.trim(),
        nama: el("nama").value.trim(),
        jenis: el("jenis").value,
        stok: Number(el("stok").value),
        harga: Number(el("harga").value),
        stok_minimum: Number(el("stok-minimum").value),
        lokasi: el("lokasi").value.trim(),
        aktif: el("aktif").value === "true"
    };

    if (data.jenis === "Elektronik") {

        data.kategori = "Elektronik";
        data.garansi_bulan = Number(el("garansi").value);

    } else {

        data.kategori = el("kategori").value.trim();
        data.satuan = el("satuan").value.trim();

    }

    el("form-error").textContent = "";
    tombol.disabled = true;

    try {

        const hasil = await apiRequest(
            id ? `/barang/${id}` : "/barang",
            id ? "PUT" : "POST",
            data
        );

        el("barang-modal").close();

        notifikasi(hasil.message);

        await muatData();

    } catch (error) {

        el("form-error").textContent = error.message;

    } finally {

        tombol.disabled = false;

    }
}


// ==========================================
// MODAL PENGELOLAAN STOK
// ==========================================

function bukaStok(id, aksi) {

    const barang = daftarBarang.find(
        item => item.id === id
    );

    if (!barang) {
        notifikasi("Barang tidak ditemukan.", "error");
        return;
    }

    el("stok-id").value = id;
    el("stok-aksi").value = aksi;

    el("stok-title").textContent =
        aksi === "tambah" ? "Tambah Stok" : "Kurangi Stok";

    el("stok-info").textContent =
        `${barang.nama} | Stok saat ini: ${barang.stok}`;

    el("jumlah-stok").value = 1;
    el("stok-error").textContent = "";

    el("stok-modal").showModal();
}


// ==========================================
// SIMPAN PERUBAHAN STOK (PATCH)
// ==========================================

async function simpanStok(event) {

    event.preventDefault();

    const id = el("stok-id").value;
    const aksi = el("stok-aksi").value;

    const jumlah = Number(
        el("jumlah-stok").value
    );

    const tombol = event.target.querySelector(
        'button[type="submit"]'
    );

    tombol.disabled = true;
    el("stok-error").textContent = "";

    try {

        const hasil = await apiRequest(
            `/barang/${id}/stok/${aksi}`,
            "PATCH",
            { jumlah: jumlah }
        );

        el("stok-modal").close();

        notifikasi(hasil.message);

        await muatData();

    } catch (error) {

        el("stok-error").textContent = error.message;

    } finally {

        tombol.disabled = false;

    }
}


// ==========================================
// KONFIRMASI HAPUS
// ==========================================

function bukaHapus(id) {

    const barang = daftarBarang.find(
        item => item.id === id
    );

    if (!barang) {
        notifikasi("Barang tidak ditemukan.", "error");
        return;
    }

    el("hapus-id").value = id;

    el("hapus-info").textContent =
        `Apakah Anda yakin ingin menghapus "${barang.nama}"?`;

    el("hapus-error").textContent = "";

    el("hapus-modal").showModal();
}


// ==========================================
// HAPUS BARANG (DELETE)
// ==========================================

async function hapusBarang() {

    const id = el("hapus-id").value;
    const tombol = el("konfirmasi-hapus");

    tombol.disabled = true;

    try {

        const hasil = await apiRequest(
            `/barang/${id}`,
            "DELETE"
        );

        el("hapus-modal").close();

        notifikasi(hasil.message);

        await muatData();

    } catch (error) {

        el("hapus-error").textContent = error.message;

    } finally {

        tombol.disabled = false;

    }
}


// ==========================================
// NAVIGASI SIDEBAR
// ==========================================

function pindahHalaman(halaman) {

    halamanAktif = halaman;

    const judul = {
        dashboard: "Dashboard Inventaris",
        barang: "Data Barang",
        menipis: "Peringatan Stok"
    };

    const deskripsi = {
        dashboard: "Kelola persediaan dan pantau kondisi barang Anda.",
        barang: "Kelola seluruh data barang dalam inventaris.",
        menipis: "Pantau barang dengan stok menipis atau habis."
    };

    el("page-title").textContent = judul[halaman];

    el("page-description").textContent =
        deskripsi[halaman];

    el("dashboard-stats").classList.toggle(
        "hidden",
        halaman !== "dashboard"
    );

    document.querySelectorAll(".nav-item").forEach(tombol => {

        tombol.classList.toggle(
            "active",
            tombol.dataset.page === halaman
        );

    });

    el("search-input").value = "";
    el("filter-kategori").value = "";
    el("filter-status").value = "";

    el("sidebar").classList.remove("open");

    tampilkanBarang();
}


// ==========================================
// EVENT LISTENER
// ==========================================

document.addEventListener("DOMContentLoaded", () => {

    el("tambah-barang").addEventListener(
        "click", bukaTambahBarang
    );

    el("jenis").addEventListener(
        "change", aturJenisBarang
    );

    el("barang-form").addEventListener(
        "submit", simpanBarang
    );

    el("stok-form").addEventListener(
        "submit", simpanStok
    );

    el("konfirmasi-hapus").addEventListener(
        "click", hapusBarang
    );

    el("search-input").addEventListener(
        "input", tampilkanBarang
    );

    el("filter-kategori").addEventListener(
        "change", tampilkanBarang
    );

    el("filter-status").addEventListener(
        "change", tampilkanBarang
    );

    el("refresh-button").addEventListener(
        "click", muatData
    );

    el("menu-toggle").addEventListener(
        "click",
        () => el("sidebar").classList.toggle("open")
    );

    document.querySelectorAll("[data-close]").forEach(tombol => {

        tombol.addEventListener("click", () => {
            el(tombol.dataset.close).close();
        });

    });

    document.querySelectorAll(".nav-item").forEach(tombol => {

        tombol.addEventListener("click", () => {
            pindahHalaman(tombol.dataset.page);
        });

    });

    el("barang-table").addEventListener("click", event => {

        const tombol = event.target.closest(
            "button[data-action]"
        );

        if (!tombol) return;

        const id = Number(tombol.dataset.id);
        const aksi = tombol.dataset.action;

        switch (aksi) {

            case "edit":
                bukaEditBarang(id);
                break;

            case "tambah":
                bukaStok(id, "tambah");
                break;

            case "kurangi":
                bukaStok(id, "kurangi");
                break;

            case "hapus":
                bukaHapus(id);
                break;

        }

    });

    aturJenisBarang();
    muatData();

    setInterval(periksaServer, 30000);

});