import streamlit as st
import pandas as pd
import random
from datetime import datetime, timedelta

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="NadiDesa Agent",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Lora:wght@400;600;700&family=DM+Sans:wght@300;400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* ── Background & Global ── */
.stApp {
    background-color: #F5F0E8;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background-color: #1C3A2E;
    border-right: 3px solid #2E5C47;
}
section[data-testid="stSidebar"] * {
    color: #D4E9DE !important;
}
section[data-testid="stSidebar"] .stRadio label {
    color: #A8CCBA !important;
    font-size: 0.9rem;
}

/* ── Header Banner ── */
.header-banner {
    background: linear-gradient(135deg, #1C3A2E 0%, #2E5C47 60%, #4A8C6E 100%);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.header-banner::before {
    content: '';
    position: absolute;
    top: -30px; right: -30px;
    width: 180px; height: 180px;
    background: rgba(255,255,255,0.04);
    border-radius: 50%;
}
.header-title {
    font-family: 'Lora', serif;
    font-size: 2.2rem;
    font-weight: 700;
    color: #E8F5EE;
    margin: 0 0 0.3rem 0;
    line-height: 1.2;
}
.header-subtitle {
    font-size: 0.95rem;
    color: #92C5A8;
    margin: 0;
    font-weight: 300;
    letter-spacing: 0.02em;
}
.header-badge {
    display: inline-block;
    background: rgba(144, 205, 170, 0.2);
    border: 1px solid rgba(144, 205, 170, 0.4);
    color: #90CDAA;
    font-size: 0.75rem;
    font-weight: 600;
    padding: 4px 12px;
    border-radius: 20px;
    margin-bottom: 0.8rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

/* ── Metric Cards ── */
.metric-card {
    background: #FFFFFF;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    border-left: 4px solid #2E5C47;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    margin-bottom: 0;
}
.metric-label {
    font-size: 0.78rem;
    color: #7A8A82;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    font-weight: 600;
    margin-bottom: 0.4rem;
}
.metric-value {
    font-family: 'Lora', serif;
    font-size: 2rem;
    font-weight: 700;
    color: #1C3A2E;
    line-height: 1;
}
.metric-sub {
    font-size: 0.8rem;
    color: #A8CCBA;
    margin-top: 0.3rem;
}

/* ── Section Title ── */
.section-title {
    font-family: 'Lora', serif;
    font-size: 1.15rem;
    font-weight: 600;
    color: #1C3A2E;
    margin: 1.5rem 0 1rem 0;
    padding-bottom: 0.5rem;
    border-bottom: 2px solid #D4E9DE;
}

/* ── Disease Cards ── */
.disease-row {
    background: white;
    border-radius: 10px;
    padding: 0.9rem 1.2rem;
    margin-bottom: 0.6rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 1px 4px rgba(0,0,0,0.05);
}
.disease-name {
    font-weight: 600;
    color: #1C3A2E;
    font-size: 0.95rem;
}
.disease-count {
    font-size: 0.85rem;
    color: #5A7A6A;
}
.badge-alert {
    background: #FDE8E8;
    color: #B03030;
    font-size: 0.72rem;
    padding: 3px 10px;
    border-radius: 20px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}
.badge-normal {
    background: #E8F5EE;
    color: #2E5C47;
    font-size: 0.72rem;
    padding: 3px 10px;
    border-radius: 20px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}
.badge-watch {
    background: #FEF3CD;
    color: #8A6A00;
    font-size: 0.72rem;
    padding: 3px 10px;
    border-radius: 20px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

/* ── Laporan Table ── */
.report-card {
    background: white;
    border-radius: 12px;
    padding: 1.2rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    margin-bottom: 1rem;
}
.report-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 0.8rem;
    padding-bottom: 0.8rem;
    border-bottom: 1px solid #EEE8DC;
}
.avatar-circle {
    width: 40px; height: 40px;
    border-radius: 50%;
    background: #D4E9DE;
    display: flex; align-items: center; justify-content: center;
    font-weight: 700; font-size: 0.85rem;
    color: #1C3A2E;
    flex-shrink: 0;
}
.report-name { font-weight: 600; color: #1C3A2E; font-size: 0.95rem; }
.report-time { font-size: 0.78rem; color: #9AAA99; }
.report-body { font-size: 0.88rem; color: #4A5C52; line-height: 1.6; }
.wa-bubble {
    background: #E8F5EE;
    border-radius: 0 10px 10px 10px;
    padding: 0.7rem 1rem;
    font-size: 0.88rem;
    color: #2A4A38;
    line-height: 1.6;
    margin-top: 0.5rem;
    border-left: 3px solid #4A8C6E;
}

/* ── Rekomendasi Box ── */
.rekom-box {
    background: #1C3A2E;
    border-radius: 12px;
    padding: 1.3rem 1.5rem;
    color: #D4E9DE;
    margin-bottom: 0.8rem;
}
.rekom-title {
    font-family: 'Lora', serif;
    font-size: 1rem;
    font-weight: 600;
    color: #90CDAA;
    margin-bottom: 0.5rem;
}
.rekom-body { font-size: 0.88rem; line-height: 1.7; color: #B8D4C6; }
.rekom-target {
    display: inline-block;
    background: rgba(144,205,170,0.15);
    border: 1px solid rgba(144,205,170,0.3);
    color: #90CDAA;
    font-size: 0.75rem;
    padding: 3px 10px;
    border-radius: 20px;
    margin-top: 0.6rem;
}

/* ── Obat Progress ── */
.obat-row {
    background: white;
    border-radius: 10px;
    padding: 1rem 1.2rem;
    margin-bottom: 0.6rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.05);
}
.obat-name { font-weight: 600; color: #1C3A2E; font-size: 0.92rem; }
.obat-info { font-size: 0.8rem; color: #7A8A82; margin-top: 2px; }
.progress-bar-bg {
    background: #EEE8DC;
    border-radius: 10px;
    height: 8px;
    margin-top: 0.6rem;
    overflow: hidden;
}
.progress-bar-fill-ok { background: #2E5C47; border-radius: 10px; height: 100%; }
.progress-bar-fill-warn { background: #E9A020; border-radius: 10px; height: 100%; }
.progress-bar-fill-crit { background: #C0392B; border-radius: 10px; height: 100%; }

/* ── Status Agen ── */
.agent-card {
    background: white;
    border-radius: 10px;
    padding: 0.9rem 1.1rem;
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 0.5rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.05);
}
.agent-dot-active {
    width: 10px; height: 10px;
    border-radius: 50%;
    background: #27AE60;
    flex-shrink: 0;
    box-shadow: 0 0 6px rgba(39,174,96,0.5);
}
.agent-dot-idle {
    width: 10px; height: 10px;
    border-radius: 50%;
    background: #E9A020;
    flex-shrink: 0;
}
.agent-name { font-weight: 600; color: #1C3A2E; font-size: 0.9rem; }
.agent-status { font-size: 0.78rem; color: #7A8A82; }

/* ── Input Kader ── */
.stTextArea textarea {
    border-radius: 10px !important;
    border: 1.5px solid #C8DDD2 !important;
    background: white !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.9rem !important;
    color: #1C3A2E !important;
}
.stTextArea textarea:focus {
    border-color: #2E5C47 !important;
    box-shadow: 0 0 0 2px rgba(46,92,71,0.12) !important;
}
.stButton > button {
    background-color: #2E5C47 !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    padding: 0.6rem 1.5rem !important;
    letter-spacing: 0.02em !important;
}
.stButton > button:hover {
    background-color: #1C3A2E !important;
}
.stSelectbox > div { border-radius: 8px !important; }

/* ── Divider ── */
hr { border-color: #D4E9DE !important; }

/* ── Notif Footer ── */
.notif-sent {
    background: #E8F5EE;
    border: 1.5px solid #90CDAA;
    border-radius: 10px;
    padding: 0.9rem 1.2rem;
    font-size: 0.88rem;
    color: #1C3A2E;
    margin-top: 0.8rem;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# DUMMY DATA
# ─────────────────────────────────────────────
DESA_LIST = ["Ds. Muara Badak", "Ds. Kota Bangun", "Ds. Sebulu", "Ds. Muara Kaman", "Ds. Tenggarong Seberang"]

laporan_masuk = [
    {"nama": "Sari W.", "inisial": "SW", "desa": "Ds. Muara Badak", "waktu": "08:14",
     "pesan": "Laporan: Anak Dimas (4th), demam 3 hari, menggigil malam. Ibu sudah beri paracetamol. Minta rujukan."},
    {"nama": "Budi H.", "inisial": "BH", "desa": "Ds. Kota Bangun", "waktu": "09:02",
     "pesan": "Pak Salim (52th), batuk berdahak >2 minggu, sesak napas ringan. BB turun. Perlu diperiksa."},
    {"nama": "Rini A.", "inisial": "RA", "desa": "Ds. Sebulu", "waktu": "09:45",
     "pesan": "Balita Fara (18bln), BB 7.5kg, TB 74cm. Kurang gizi. Sudah 3 bulan tidak naik."},
    {"nama": "Ahmad K.", "inisial": "AK", "desa": "Ds. Muara Kaman", "waktu": "10:30",
     "pesan": "5 warga demam tinggi dalam seminggu ini. Kemungkinan malaria kambuh lagi musim hujan."},
]

penyakit_data = [
    {"nama": "Malaria", "kasus": 23, "trend": "+5 minggu ini", "status": "alert"},
    {"nama": "ISPA", "kasus": 41, "trend": "+2 minggu ini", "status": "watch"},
    {"nama": "Stunting (balita)", "kasus": 18, "trend": "stabil", "status": "normal"},
    {"nama": "Diare", "kasus": 9, "trend": "-1 minggu ini", "status": "normal"},
    {"nama": "DBD", "kasus": 4, "trend": "+1 minggu ini", "status": "watch"},
]

obat_stok = [
    {"nama": "Artesunat (Malaria)", "stok": 12, "kebutuhan": 30, "unit": "blister"},
    {"nama": "Amoksisilin 500mg", "stok": 80, "kebutuhan": 100, "unit": "tablet"},
    {"nama": "Oralit Sachet", "stok": 45, "kebutuhan": 50, "unit": "sachet"},
    {"nama": "Paracetamol Syr.", "stok": 6, "kebutuhan": 25, "unit": "botol"},
    {"nama": "Zinc 20mg", "stok": 30, "kebutuhan": 40, "unit": "tablet"},
]

rekomendasi_list = [
    {"judul": "Waspada Klaster Malaria — Muara Badak & Muara Kaman",
     "isi": "Terdeteksi 8 kasus baru dalam 7 hari terakhir. Rekomendasi: segera distribusi kelambu insektisida, fogging prioritas RT 04–06, survei darah massal minimal 50 warga.",
     "target": "→ Dinkes Kutai Kartanegara"},
    {"judul": "Stok Artesunat Kritis — Butuh Pengadaan Mendesak",
     "isi": "Estimasi stok habis dalam 4 hari jika tren kasus malaria berlanjut. Permintaan pengadaan darurat 50 blister artesunat + 20 botol paracetamol sirup ke gudang farmasi dinkes.",
     "target": "→ Gudang Farmasi Dinkes"},
    {"judul": "Intervensi Stunting — 3 Balita Prioritas di Ds. Sebulu",
     "isi": "3 balita di bawah -3 SD z-score BB/TB. Rekomendasikan kunjungan gizi terpadu + PMT selama 90 hari. Koordinasi dengan bidan desa setempat.",
     "target": "→ Program Gizi Puskesmas"},
]

agen_status = [
    {"nama": "Agen Penerima Laporan (WA Bot)", "status": "Aktif — 4 laporan diterima hari ini", "aktif": True},
    {"nama": "Agen Deteksi Pola Penyakit", "status": "Analisis berjalan — update 10 mnt lalu", "aktif": True},
    {"nama": "Agen Prediksi Kebutuhan Obat", "status": "Proyeksi 7 hari ke depan selesai", "aktif": True},
    {"nama": "Agen Pelaporan ke Dinkes", "status": "Menunggu konfirmasi pengiriman", "aktif": False},
]


# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🏥 NadiDesa")
    st.markdown("**Agen Kesehatan Komunitas 3T**")
    st.markdown("---")

    halaman = st.radio("Navigasi", [
        "📊  Dashboard",
        "📨  Laporan Kader",
        "💊  Stok & Prediksi Obat",
        "📋  Rekomendasi & Kiriman",
        "⚙️  Status Agen",
    ])

    st.markdown("---")
    st.markdown("**Wilayah Aktif**")
    desa_pilih = st.selectbox("Pilih Desa", ["Semua Desa"] + DESA_LIST, label_visibility="collapsed")

    st.markdown("---")
    now = datetime.now().strftime("%d %b %Y, %H:%M")
    st.markdown(f"<small style='color:#6A9A7A'>Terakhir diperbarui:<br>{now} WITA</small>", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div class="header-banner">
  <div class="header-badge">Kalimantan Timur · Daerah 3T</div>
  <div class="header-title">🏥 NadiDesa Agent</div>
  <div class="header-subtitle">Agen kesehatan komunitas cerdas untuk Puskesmas pedalaman — otomatisasi laporan kader, deteksi penyakit, dan rekomendasi ke Dinkes.</div>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# PAGE: DASHBOARD
# ─────────────────────────────────────────────
if "Dashboard" in halaman:

    # Metrik utama
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""<div class="metric-card">
            <div class="metric-label">Laporan Masuk Hari Ini</div>
            <div class="metric-value">4</div>
            <div class="metric-sub">dari 5 desa aktif</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""<div class="metric-card" style="border-left-color:#C0392B">
            <div class="metric-label">Kasus Perlu Tindak Lanjut</div>
            <div class="metric-value">7</div>
            <div class="metric-sub">2 prioritas tinggi</div>
        </div>""", unsafe_allow_html=True)
    with col3:
        st.markdown("""<div class="metric-card" style="border-left-color:#E9A020">
            <div class="metric-label">Stok Obat Kritis</div>
            <div class="metric-value">2</div>
            <div class="metric-sub">item perlu pengadaan</div>
        </div>""", unsafe_allow_html=True)
    with col4:
        st.markdown("""<div class="metric-card" style="border-left-color:#2980B9">
            <div class="metric-label">Rekomendasi Terkirim</div>
            <div class="metric-value">3</div>
            <div class="metric-sub">ke Dinkes minggu ini</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Pola Penyakit Aktif</div>", unsafe_allow_html=True)
    for p in penyakit_data:
        badge = f'<span class="badge-{p["status"]}">{p["status"].upper()}</span>'
        st.markdown(f"""
        <div class="disease-row">
            <div>
                <div class="disease-name">{p["nama"]}</div>
                <div class="disease-count">{p["kasus"]} kasus terkonfirmasi · Tren: {p["trend"]}</div>
            </div>
            {badge}
        </div>""", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Status Agen</div>", unsafe_allow_html=True)
    for ag in agen_status:
        dot = 'agent-dot-active' if ag["aktif"] else 'agent-dot-idle'
        st.markdown(f"""
        <div class="agent-card">
            <div class="{dot}"></div>
            <div>
                <div class="agent-name">{ag["nama"]}</div>
                <div class="agent-status">{ag["status"]}</div>
            </div>
        </div>""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# PAGE: LAPORAN KADER
# ─────────────────────────────────────────────
elif "Laporan" in halaman:
    st.markdown("<div class='section-title'>Laporan Masuk via WhatsApp</div>", unsafe_allow_html=True)

    for lap in laporan_masuk:
        st.markdown(f"""
        <div class="report-card">
            <div class="report-header">
                <div class="avatar-circle">{lap["inisial"]}</div>
                <div>
                    <div class="report-name">Kader {lap["nama"]} — {lap["desa"]}</div>
                    <div class="report-time">Hari ini · {lap["waktu"]} WITA</div>
                </div>
            </div>
            <div class="wa-bubble">{lap["pesan"]}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("<div class='section-title'>Simulasi Input Laporan Kader</div>", unsafe_allow_html=True)
    st.caption("Simulasikan pesan WhatsApp dari kader posyandu ke sistem.")

    col_a, col_b = st.columns([2, 1])
    with col_a:
        pesan_baru = st.text_area("Pesan dari kader:", height=120,
            placeholder="Contoh: Balita Ani (2th) BB 7kg tidak naik 3 bulan, kurang nafsu makan...")
    with col_b:
        nama_kader = st.text_input("Nama kader:", placeholder="Sari Wulandari")
        desa_kader = st.selectbox("Desa:", DESA_LIST)

    if st.button("Kirim ke Agen 📨"):
        if pesan_baru:
            st.markdown(f"""
            <div class="notif-sent">
                ✅ <strong>Laporan diterima!</strong> Agen sedang menganalisis pesan dari <strong>{nama_kader or 'Kader'}</strong> ({desa_kader}).
                Hasil analisis akan tersedia dalam &lt;2 menit.
            </div>""", unsafe_allow_html=True)
        else:
            st.warning("Masukkan pesan terlebih dahulu.")


# ─────────────────────────────────────────────
# PAGE: STOK & PREDIKSI OBAT
# ─────────────────────────────────────────────
elif "Stok" in halaman:
    st.markdown("<div class='section-title'>Stok Obat & Prediksi Kebutuhan</div>", unsafe_allow_html=True)
    st.caption("Proyeksi berdasarkan tren kasus 14 hari terakhir.")

    for ob in obat_stok:
        pct = int((ob["stok"] / ob["kebutuhan"]) * 100)
        if pct < 40:
            warna = "crit"
            label = f'<span class="badge-alert">KRITIS</span>'
        elif pct < 70:
            warna = "warn"
            label = f'<span class="badge-watch">PERLU PANTAU</span>'
        else:
            warna = "ok"
            label = f'<span class="badge-normal">AMAN</span>'

        st.markdown(f"""
        <div class="obat-row">
            <div style="display:flex;justify-content:space-between;align-items:center">
                <div>
                    <div class="obat-name">{ob["nama"]}</div>
                    <div class="obat-info">{ob["stok"]} / {ob["kebutuhan"]} {ob["unit"]} tersisa</div>
                </div>
                {label}
            </div>
            <div class="progress-bar-bg">
                <div class="progress-bar-fill-{warna}" style="width:{min(pct,100)}%"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.info("💡 **Prediksi Agen:** Jika tren malaria berlanjut (+5 kasus/minggu), stok Artesunat habis dalam **~4 hari**. Pengadaan darurat direkomendasikan segera.")

    if st.button("Buat Permintaan Pengadaan Otomatis 📦"):
        st.success("✅ Permintaan pengadaan telah dikirim ke Gudang Farmasi Dinkes Kutai Kartanegara. Nomor referensi: REQ-2024-0847")


# ─────────────────────────────────────────────
# PAGE: REKOMENDASI & KIRIMAN
# ─────────────────────────────────────────────
elif "Rekomendasi" in halaman:
    st.markdown("<div class='section-title'>Rekomendasi Otomatis ke Dinkes</div>", unsafe_allow_html=True)
    st.caption("Dihasilkan oleh agen berdasarkan analisis pola laporan masuk.")

    for rek in rekomendasi_list:
        st.markdown(f"""
        <div class="rekom-box">
            <div class="rekom-title">⚡ {rek["judul"]}</div>
            <div class="rekom-body">{rek["isi"]}</div>
            <div class="rekom-target">{rek["target"]}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Kirim Semua ke Dinkes 📤"):
            st.success("✅ 3 rekomendasi berhasil dikirim ke Dinkes Kutai Kartanegara via email & dashboard dinkes.")
    with col2:
        if st.button("Unduh Laporan PDF 📄"):
            st.info("📄 Laporan PDF minggu ini sedang digenerate...")


# ─────────────────────────────────────────────
# PAGE: STATUS AGEN
# ─────────────────────────────────────────────
elif "Status" in halaman:
    st.markdown("<div class='section-title'>Status & Log Agen</div>", unsafe_allow_html=True)

    for ag in agen_status:
        dot = 'agent-dot-active' if ag["aktif"] else 'agent-dot-idle'
        status_color = "#27AE60" if ag["aktif"] else "#E9A020"
        st.markdown(f"""
        <div class="agent-card" style="padding: 1rem 1.2rem;">
            <div class="{dot}"></div>
            <div style="flex:1">
                <div class="agent-name">{ag["nama"]}</div>
                <div class="agent-status">{ag["status"]}</div>
            </div>
            <div style="font-size:0.78rem;color:{status_color};font-weight:600">
                {"● AKTIF" if ag["aktif"] else "● IDLE"}
            </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Log Aktivitas Terbaru</div>", unsafe_allow_html=True)
    log_data = [
        {"waktu": "10:32", "agen": "Deteksi Pola", "aksi": "Klaster malaria baru terdeteksi di 2 desa", "level": "⚠️"},
        {"waktu": "10:15", "agen": "Penerima Laporan", "aksi": "Laporan dari Kader Ahmad K. diproses", "level": "✅"},
        {"waktu": "09:58", "agen": "Prediksi Obat", "aksi": "Proyeksi stok artesunat: kritis dalam 4 hari", "level": "🔴"},
        {"waktu": "09:45", "agen": "Penerima Laporan", "aksi": "Laporan dari Kader Rini A. diproses", "level": "✅"},
        {"waktu": "09:12", "agen": "Pelaporan Dinkes", "aksi": "Rekomendasi stunting terkirim ke Dinkes", "level": "✅"},
    ]
    df_log = pd.DataFrame(log_data)
    df_log.columns = ["Waktu", "Agen", "Aktivitas", "Status"]
    st.dataframe(df_log, use_container_width=True, hide_index=True)
