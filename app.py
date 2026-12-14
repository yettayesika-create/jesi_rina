"""
Project Akhir Arsitektur dan Organisasi Komputer
Aplikasi Analisis dan Rekomendasi Arsitektur Komputer Berbasis Streamlit
Studi kasus : Komputer Gaming
Catatan     : seluruh angka performa, spesifikasi contoh, dan harga adalah DATA SIMULASI.

Menjalankan : python -m streamlit run app_gaming.py
"""

import streamlit as st

st.set_page_config(page_title="Arkom Analyzer", page_icon="🎮", layout="wide")

# ----------------------------------------------------------------------
# DATA SIMULASI
# ----------------------------------------------------------------------
STUDI_KASUS = "Komputer Gaming"

# Skenario pengujian dari soal (CPU, RAM, Storage I/O).
# Nilai GPU ditambahkan sendiri sebagai data simulasi pelengkap,
# karena GPU adalah komponen utama pada komputer gaming.
SKENARIO = {
    "Ringan": {"CPU": 20, "RAM": 30, "Storage I/O": 15, "GPU": 15},
    "Sedang": {"CPU": 65, "RAM": 75, "Storage I/O": 50, "GPU": 60},
    "Berat": {"CPU": 95, "RAM": 90, "Storage I/O": 88, "GPU": 95},
}

# Kebutuhan dasar berdasarkan resolusi dan target FPS
KEBUTUHAN_TARGET = {
    "1080p 60 FPS": {"ram": 16, "core": 6, "vram": 6},
    "1440p 144 FPS": {"ram": 16, "core": 8, "vram": 8},
    "4K 60 FPS": {"ram": 32, "core": 8, "vram": 16},
}

# Penyebab, dampak, dan rekomendasi (dipakai bila status Warning / Critical)
ANALISIS = {
    "CPU": {
        "penyebab": "Game modern menjalankan fisika, AI karakter, dan draw call secara "
                    "bersamaan, ditambah aplikasi latar (voice chat, streaming), sehingga "
                    "core dan clock speed tidak cukup.",
        "dampak": "FPS turun dan tidak stabil (stuttering), frame time naik, "
                  "dan GPU harus menunggu CPU menyelesaikan pekerjaannya.",
        "rekomendasi": "Gunakan CPU dengan core lebih banyak, clock tinggi, dan cache L3 "
                       "besar, serta tutup aplikasi latar saat bermain.",
    },
    "RAM": {
        "penyebab": "Game, browser, Discord, dan aplikasi streaming memakai memori "
                    "bersamaan, sementara kapasitas atau channel RAM terbatas.",
        "dampak": "Terjadi stuttering, waktu loading lama, dan sistem mulai paging "
                  "ke storage sehingga game terasa tersendat.",
        "rekomendasi": "Tambah RAM menjadi 32 GB dalam konfigurasi dual-channel dengan "
                       "kecepatan tinggi, dan tutup aplikasi latar yang tidak perlu.",
    },
    "Storage I/O": {
        "penyebab": "Game open-world memuat aset tekstur dan level besar secara terus-menerus "
                    "dari storage, apalagi jika storage lambat atau hampir penuh.",
        "dampak": "Loading screen lama, tekstur terlambat muncul (pop-in), "
                  "dan terjadi hitch saat game memuat area baru.",
        "rekomendasi": "Pasang game di SSD NVMe PCIe Gen4, sisakan ruang kosong minimal "
                       "15-20 persen, dan manfaatkan fitur DirectStorage bila didukung.",
    },
    "GPU": {
        "penyebab": "Resolusi, pengaturan grafis (ray tracing, tekstur ultra), dan VRAM "
                    "melebihi kemampuan GPU saat ini.",
        "dampak": "FPS turun di bawah target, frame time tidak stabil, dan VRAM penuh "
                  "membuat game tersendat atau tekstur diturunkan otomatis.",
        "rekomendasi": "Gunakan GPU yang lebih kuat dengan VRAM cukup, turunkan resolusi "
                       "atau pengaturan grafis, dan aktifkan upscaling seperti DLSS/FSR.",
    },
}

# Alternatif konfigurasi arsitektur (minimal dua)
KONFIGURASI = {
    "A - Awal": {
        "CPU": "Intel Core i5-12400F",
        "Arsitektur": "x86-64",
        "Core": 6, "Thread": 12, "Clock": "2,5-4,4 GHz",
        "Cache L1": "Per core: 32 KB instruksi + 48 KB data",
        "Cache L2": "7,5 MB total", "Cache L3": "18 MB",
        "RAM": 16, "Tipe RAM": "DDR4 3200 MHz (dual channel)",
        "Storage": 512, "Jenis storage": "SSD NVMe Gen3", "Kecepatan": "3.000 MB/s",
        "GPU": "NVIDIA RTX 3050", "VRAM": 8,
        "FPS": "Sekitar 70 FPS pada 1080p",
        "PCIe": "PCIe 4.0 x16 (GPU) + x4 (NVMe)", "Biaya": 11_000_000,
    },
    "B - Upgrade": {
        "CPU": "AMD Ryzen 7 5700X",
        "Arsitektur": "x86-64",
        "Core": 8, "Thread": 16, "Clock": "3,4-4,6 GHz",
        "Cache L1": "Per core: 32 KB instruksi + 32 KB data",
        "Cache L2": "4 MB total", "Cache L3": "32 MB",
        "RAM": 32, "Tipe RAM": "DDR4 3600 MHz (dual channel)",
        "Storage": 1024, "Jenis storage": "SSD NVMe Gen4", "Kecepatan": "5.000 MB/s",
        "GPU": "NVIDIA RTX 4060 Ti", "VRAM": 8,
        "FPS": "Sekitar 120 FPS pada 1440p",
        "PCIe": "PCIe 4.0 x16 (GPU) + x4 (NVMe)", "Biaya": 17_500_000,
    },
    "C - High-End": {
        "CPU": "AMD Ryzen 7 7800X3D",
        "Arsitektur": "x86-64",
        "Core": 8, "Thread": 16, "Clock": "4,2-5,0 GHz",
        "Cache L1": "Per core: 32 KB instruksi + 32 KB data",
        "Cache L2": "8 MB total", "Cache L3": "96 MB (3D V-Cache)",
        "RAM": 32, "Tipe RAM": "DDR5 6000 MHz (dual channel)",
        "Storage": 2048, "Jenis storage": "SSD NVMe Gen4", "Kecepatan": "7.000 MB/s",
        "GPU": "NVIDIA RTX 4080 Super", "VRAM": 16,
        "FPS": "Sekitar 100 FPS pada 4K",
        "PCIe": "PCIe 4.0 x16 (GPU) + x4 (NVMe)", "Biaya": 38_000_000,
    },
}


# ----------------------------------------------------------------------
# FUNGSI BANTU
# ----------------------------------------------------------------------
def klasifikasi(nilai):
    """Klasifikasi simulasi: 0-69 Normal, 70-84 Warning, 85-100 Critical."""
    if nilai >= 85:
        return "Critical"
    elif nilai >= 70:
        return "Warning"
    else:
        return "Normal"


def tampilkan_status(nama, nilai):
    """Tampilkan status komponen dengan st.success / st.warning / st.error."""
    status = klasifikasi(nilai)
    if status == "Critical":
        st.error(f"{nama}: {nilai}% - Critical (potensi bottleneck)")
    elif status == "Warning":
        st.warning(f"{nama}: {nilai}% - Warning (mendekati batas)")
    else:
        st.success(f"{nama}: {nilai}% - Normal")
    return status


def rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")


def hitung_kebutuhan(target, jumlah_game, streaming):
    """Estimasi manual kebutuhan minimum berdasarkan target dan penggunaan."""
    dasar = KEBUTUHAN_TARGET[target]
    ram = dasar["ram"]
    core = dasar["core"]
    vram = dasar["vram"]
    storage = 100 + jumlah_game * 80
    if streaming == "Ya":
        ram += 8
        core += 2
    return ram, storage, core, vram


def cek_konfigurasi(spek, ram_min, storage_min, core_min, vram_min, anggaran):
    """Mengembalikan daftar kekurangan konfigurasi terhadap kebutuhan."""
    kurang = []
    if spek["RAM"] < ram_min:
        kurang.append("RAM kurang")
    if spek["Storage"] < storage_min:
        kurang.append("Storage kurang")
    if spek["Core"] < core_min:
        kurang.append("Core kurang")
    if spek["VRAM"] < vram_min:
        kurang.append("VRAM kurang")
    if spek["Biaya"] > anggaran:
        kurang.append("Melebihi anggaran")
    return kurang


# ----------------------------------------------------------------------
# SIDEBAR : IDENTITAS, MENU, DAN PENGATURAN
# ----------------------------------------------------------------------
st.sidebar.title("ARKOM ANALYZER")
st.sidebar.subheader("Identitas mahasiswa")
nama = st.sidebar.text_input("Nama", value="Yetta Yesika Syerin Nababan")
nim = st.sidebar.text_input("NIM", value="261011401180")
kelas = st.sidebar.text_input("Kelas", value="01TPLP005")
anggota = st.sidebar.text_input("Anggota kelompok", value="- (dikerjakan mandiri)")
st.sidebar.caption("Teknik Informatika S-1 | Universitas Pamulang")

st.sidebar.markdown("---")
menu = st.sidebar.radio(
    "Menu",
    [
        "Dashboard",
        "Kebutuhan Sistem",
        "Spesifikasi Hardware",
        "I/O dan Interconnection",
        "Analisis Performa",
        "Bottleneck",
        "Alternatif Arsitektur",
        "Rekomendasi",
        "Skenario Pengujian",
    ],
)

st.sidebar.markdown("---")
st.sidebar.subheader("Pengaturan kebutuhan sistem")
anggaran = st.sidebar.number_input("Anggaran (Rp)", min_value=1_000_000,
                                   max_value=100_000_000, value=20_000_000,
                                   step=500_000)
target = st.sidebar.selectbox(
    "Resolusi dan target FPS",
    ["1440p 144 FPS", "1080p 60 FPS", "4K 60 FPS"],
)
jumlah_game = st.sidebar.number_input("Jumlah game terinstal", min_value=1,
                                      max_value=50, value=8, step=1)
streaming = st.sidebar.selectbox("Streaming sambil bermain", ["Tidak", "Ya"])

ram_min, storage_min, core_min, vram_min = hitung_kebutuhan(target, jumlah_game,
                                                            streaming)

st.sidebar.markdown("---")
st.sidebar.subheader("Simulasi penggunaan hardware")
mode = st.sidebar.selectbox(
    "Sumber data performa",
    ["Skenario Ringan", "Skenario Sedang", "Skenario Berat", "Input manual"],
    index=3,
)

if mode == "Input manual":
    cpu_use = st.sidebar.slider("CPU (%)", 0, 100, 55)
    ram_use = st.sidebar.slider("RAM (%)", 0, 100, 78)
    storage_use = st.sidebar.slider("Storage I/O (%)", 0, 100, 35)
    gpu_use = st.sidebar.slider("GPU (%)", 0, 100, 96)
else:
    data = SKENARIO[mode.replace("Skenario ", "")]
    cpu_use = data["CPU"]
    ram_use = data["RAM"]
    storage_use = data["Storage I/O"]
    gpu_use = data["GPU"]

penggunaan = {
    "CPU": cpu_use,
    "RAM": ram_use,
    "Storage I/O": storage_use,
    "GPU": gpu_use,
}

# ----------------------------------------------------------------------
# HEADER UTAMA
# ----------------------------------------------------------------------
st.title("Computer Architecture Analyzer")
st.caption(f"Project Akhir Arsitektur dan Organisasi Komputer | {STUDI_KASUS}")
st.info("Seluruh angka performa, spesifikasi contoh, dan harga adalah data simulasi, "
        "bukan monitoring langsung.")

# ----------------------------------------------------------------------
# HALAMAN
# ----------------------------------------------------------------------
if menu == "Dashboard":
    st.subheader(f"{nama} | {nim}")
    st.write(f"Kelas {kelas} | Anggota kelompok: {anggota}")
    st.write(f"Studi kasus: {STUDI_KASUS} | Target: {target} | "
             f"Anggaran {rupiah(anggaran)} | Mode data: {mode}")

    kolom = st.columns(4)
    for k, (komponen, nilai) in zip(kolom, penggunaan.items()):
        k.metric(komponen, f"{nilai}%")
        k.progress(nilai / 100)

    st.subheader("Grafik performa hardware")
    st.bar_chart({"Penggunaan (%)": penggunaan})

    st.subheader("Hasil analisis")
    for komponen, nilai in penggunaan.items():
        tampilkan_status(komponen, nilai)

elif menu == "Kebutuhan Sistem":
    st.header("Identifikasi kebutuhan sistem")
    st.table([
        {"Parameter": "Studi kasus", "Kebutuhan": STUDI_KASUS},
        {"Parameter": "Target resolusi / FPS", "Kebutuhan": target},
        {"Parameter": "Jumlah game terinstal", "Kebutuhan": str(jumlah_game)},
        {"Parameter": "Streaming sambil bermain", "Kebutuhan": streaming},
        {"Parameter": "Anggaran", "Kebutuhan": rupiah(anggaran)},
        {"Parameter": "RAM minimum", "Kebutuhan": f"{ram_min} GB"},
        {"Parameter": "Storage minimum", "Kebutuhan": f"{storage_min} GB"},
        {"Parameter": "Core minimum", "Kebutuhan": str(core_min)},
        {"Parameter": "VRAM minimum", "Kebutuhan": f"{vram_min} GB"},
    ])
    st.write("Komputer gaming memproses logika game, fisika, dan rendering grafis "
             "secara real-time sehingga membutuhkan CPU yang cepat, GPU yang kuat, "
             "RAM yang cukup, dan storage yang responsif.")
    st.write("Workload utama adalah CPU dan GPU-intensive, sedangkan RAM dan storage "
             "menentukan kelancaran loading dan kestabilan frame time.")
    st.caption("Estimasi kebutuhan dihitung manual berdasarkan target resolusi/FPS: "
               "1080p (RAM 16 GB, 6 core, VRAM 6 GB), 1440p (RAM 16 GB, 8 core, "
               "VRAM 8 GB), 4K (RAM 32 GB, 8 core, VRAM 16 GB). Storage = 100 GB + "
               "80 GB per game. Streaming menambah 8 GB RAM dan 2 core. Ini estimasi "
               "sederhana, bukan standar baku.")

elif menu == "Spesifikasi Hardware":
    st.header("Spesifikasi konfigurasi awal")
    a = KONFIGURASI["A - Awal"]
    st.table([
        {"Komponen": "CPU", "Spesifikasi": a["CPU"]},
        {"Komponen": "Arsitektur", "Spesifikasi": a["Arsitektur"]},
        {"Komponen": "Core / Thread", "Spesifikasi": f"{a['Core']} / {a['Thread']}"},
        {"Komponen": "Clock", "Spesifikasi": a["Clock"]},
        {"Komponen": "Cache L1", "Spesifikasi": a["Cache L1"]},
        {"Komponen": "Cache L2", "Spesifikasi": a["Cache L2"]},
        {"Komponen": "Cache L3", "Spesifikasi": a["Cache L3"]},
        {"Komponen": "RAM", "Spesifikasi": f"{a['RAM']} GB {a['Tipe RAM']}"},
        {"Komponen": "Storage", "Spesifikasi": f"{a['Jenis storage']} {a['Storage']} GB"},
        {"Komponen": "Kecepatan baca/tulis", "Spesifikasi": a["Kecepatan"]},
        {"Komponen": "GPU", "Spesifikasi": f"{a['GPU']} ({a['VRAM']} GB VRAM)"},
        {"Komponen": "Jalur ekspansi", "Spesifikasi": a["PCIe"]},
    ])
    st.caption("Cache L1 paling dekat dengan core, L2 menyimpan data tambahan, dan L3 "
               "umumnya dibagi antarcore. Pada game, cache L3 yang besar membantu CPU "
               "mengakses data game lebih cepat.")

elif menu == "I/O dan Interconnection":
    st.header("Hubungan antar komponen")
    st.graphviz_chart("""
    digraph {
        CPU -> "Memory bus";
        CPU -> "PCIe x16";
        CPU -> "PCIe x4 (NVMe)";
        CPU -> Chipset;
        "Memory bus" -> RAM;
        "Memory bus" -> Cache;
        "PCIe x16" -> GPU;
        GPU -> Monitor;
        "PCIe x4 (NVMe)" -> "SSD NVMe";
        Chipset -> SATA;
        Chipset -> USB;
        Chipset -> Ethernet;
        SATA -> "HDD/SSD tambahan";
        USB -> "Keyboard, mouse, headset";
        Ethernet -> "Server game online";
    }
    """)
    st.table([
        {"Interconnection": "Memory bus", "Fungsi": "Jalur data CPU - RAM"},
        {"Interconnection": "PCIe x16", "Fungsi": "Menghubungkan GPU dengan CPU"},
        {"Interconnection": "PCIe x4 (NVMe)", "Fungsi": "Menghubungkan SSD NVMe untuk game dan sistem"},
        {"Interconnection": "SATA", "Fungsi": "HDD atau SSD tambahan untuk penyimpanan game"},
        {"Interconnection": "USB", "Fungsi": "Keyboard, mouse, headset, dan controller"},
        {"Interconnection": "Ethernet", "Fungsi": "Koneksi ke server game online"},
        {"Interconnection": "HDMI / DisplayPort", "Fungsi": "Keluaran video dari GPU ke monitor"},
    ])
    st.caption("Diagram menyederhanakan topologi aktual berdasarkan motherboard.")

elif menu == "Analisis Performa":
    st.header("Analisis performa")
    kolom = st.columns(4)
    for k, (komponen, nilai) in zip(kolom, penggunaan.items()):
        k.metric(komponen, f"{nilai}%")
        k.progress(nilai / 100)

    st.subheader("Grafik performa hardware")
    st.bar_chart({"Penggunaan (%)": penggunaan})

    st.subheader("Perbandingan tiga skenario")
    tabel = []
    for nama_skenario, nilai_skenario in SKENARIO.items():
        baris = {"Skenario": nama_skenario}
        for komponen, nilai in nilai_skenario.items():
            baris[komponen] = f"{nilai}% ({klasifikasi(nilai)})"
        tabel.append(baris)
    st.table(tabel)

    st.line_chart({
        komponen: {s: SKENARIO[s][komponen] for s in SKENARIO}
        for komponen in ["CPU", "RAM", "Storage I/O", "GPU"]
    })
    st.caption("Beban naik dari Ringan ke Berat; pada komputer gaming, GPU dan CPU "
               "adalah komponen yang paling cepat mendekati batas.")

elif menu == "Bottleneck":
    st.header("Deteksi potensi bottleneck")
    daftar_masalah = []
    for komponen, nilai in penggunaan.items():
        status = tampilkan_status(komponen, nilai)
        if status != "Normal":
            daftar_masalah.append((komponen, nilai, status))
            info = ANALISIS[komponen]
            st.write(f"**Penyebab:** {info['penyebab']}")
            st.write(f"**Dampak:** {info['dampak']}")
            st.write(f"**Rekomendasi:** {info['rekomendasi']}")

    if not daftar_masalah:
        st.success("Seluruh komponen berada pada rentang Normal. "
                   "Tidak ada indikasi bottleneck.")
    else:
        terparah = max(daftar_masalah, key=lambda x: x[1])
        st.warning(f"Komponen paling berisiko: {terparah[0]} ({terparah[1]}%).")

    st.caption("Ambang simulasi: 0-69% Normal, 70-84% Warning, 85-100% Critical. "
               "Ambang ini bukan bukti pasti bottleneck perangkat nyata; validasi "
               "dengan pengujian nyata sebelum upgrade.")

elif menu == "Alternatif Arsitektur":
    st.header("Perbandingan alternatif")
    tabel = []
    for nama_k, spek in KONFIGURASI.items():
        kurang = cek_konfigurasi(spek, ram_min, storage_min, core_min, vram_min,
                                 anggaran)
        status = "Sesuai" if not kurang else ", ".join(kurang)
        tabel.append({
            "Nama": nama_k,
            "CPU": spek["CPU"],
            "Core/Thread": f"{spek['Core']}/{spek['Thread']}",
            "RAM (GB)": spek["RAM"],
            "GPU": f"{spek['GPU']} ({spek['VRAM']} GB)",
            "Storage": f"{spek['Jenis storage']} {spek['Storage']} GB",
            "Biaya": rupiah(spek["Biaya"]),
            "Status anggaran/kebutuhan": status,
        })
    st.table(tabel)

    kiri, kanan = st.columns(2)
    with kiri:
        st.subheader("Biaya (Rp)")
        st.bar_chart({"Biaya (Rp)": {k: v["Biaya"] for k, v in KONFIGURASI.items()}})
    with kanan:
        st.subheader("VRAM GPU (GB)")
        st.bar_chart({"VRAM (GB)": {k: v["VRAM"] for k, v in KONFIGURASI.items()}})

    st.write("A paling ekonomis untuk 1080p, B menaikkan core, RAM, dan storage "
             "sehingga cocok untuk 1440p, dan C memberi performa tertinggi untuk 4K "
             "dengan biaya terbesar.")

elif menu == "Rekomendasi":
    st.header("Rekomendasi solusi")
    for komponen, nilai in penggunaan.items():
        tampilkan_status(komponen, nilai)

    ada_masalah = any(klasifikasi(n) != "Normal" for n in penggunaan.values())

    # Cari konfigurasi termurah yang memenuhi kebutuhan dan anggaran
    kandidat = []
    for nama_k, spek in KONFIGURASI.items():
        kurang = cek_konfigurasi(spek, ram_min, storage_min, core_min, vram_min,
                                 anggaran)
        if not kurang:
            # jika ada bottleneck, konfigurasi awal tidak dianggap solusi
            if ada_masalah and nama_k == "A - Awal":
                continue
            kandidat.append((spek["Biaya"], nama_k))

    st.markdown("---")
    if kandidat:
        kandidat.sort()
        biaya, terpilih = kandidat[0]
        spek = KONFIGURASI[terpilih]
        st.success(f"Konfigurasi terpilih: {terpilih}")
        st.write(f"CPU: {spek['CPU']} ({spek['Core']} core / {spek['Thread']} thread)")
        st.write(f"GPU: {spek['GPU']} ({spek['VRAM']} GB VRAM)")
        st.write(f"RAM: {spek['RAM']} GB {spek['Tipe RAM']}")
        st.write(f"Storage: {spek['Jenis storage']} {spek['Storage']} GB "
                 f"({spek['Kecepatan']})")
        st.write(f"Estimasi performa (simulasi): {spek['FPS']}")
        st.write(f"Total biaya: {rupiah(biaya)}")
        st.write(f"Sisa anggaran: {rupiah(anggaran - biaya)}")
        alasan = "memenuhi seluruh batas kapasitas dengan biaya terendah"
        if ada_masalah:
            alasan += " dan mengatasi komponen yang berstatus Warning/Critical"
        st.write(f"Alasan: {alasan}.")
    else:
        st.error("Tidak ada konfigurasi yang memenuhi kebutuhan dalam anggaran ini. "
                 "Naikkan anggaran atau turunkan target resolusi/FPS.")

    st.caption("Pastikan kapasitas dan performa dikonfirmasi dengan pengujian nyata "
               "sebelum membeli perangkat.")

elif menu == "Skenario Pengujian":
    st.header("Hasil pengujian tiga skenario")
    st.write("Klasifikasi simulasi: 0-69% Normal; 70-84% Warning; "
             "85-100% Critical (indikasi potensi bottleneck).")
    for nama_skenario, nilai_skenario in SKENARIO.items():
        st.subheader(f"Skenario {nama_skenario}")
        kolom = st.columns(4)
        for k, (komponen, nilai) in zip(kolom, nilai_skenario.items()):
            k.metric(komponen, f"{nilai}%", klasifikasi(nilai), delta_color="off")

        ada = False
        for komponen, nilai in nilai_skenario.items():
            status = klasifikasi(nilai)
            if status != "Normal":
                ada = True
                with st.expander(f"{komponen} - {status} ({nilai}%)"):
                    info = ANALISIS[komponen]
                    st.write(f"**Penyebab:** {info['penyebab']}")
                    st.write(f"**Dampak:** {info['dampak']}")
                    st.write(f"**Rekomendasi:** {info['rekomendasi']}")
        if not ada:
            st.success("Semua komponen Normal. Penyebab: beban game ringan. Dampak: "
                       "FPS stabil dan loading cepat. Rekomendasi: konfigurasi saat "
                       "ini sudah memadai.")
    st.caption("Ambang ini bukan bukti pasti bottleneck perangkat nyata.")

# ----------------------------------------------------------------------
# FOOTER
# ----------------------------------------------------------------------
st.markdown("---")
st.caption(f"Developed by {nama} | {nim} | {kelas} | Python & Streamlit")