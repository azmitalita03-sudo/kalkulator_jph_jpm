import io
import math
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

# =========================================================
# 1. KONFIGURASI HALAMAN & GAYA ANTARMUKA TEKNIK
# =========================================================
st.set_page_config(
    page_title="SIPANDANG | Perhitungan JPH & JPM (Bina Marga 2021)",
    layout="wide",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        color: #0f172a;
    }
    .stApp {
        background-color: #f1f5f9;
    }
    [data-testid="stSidebar"] {
        background-color: #e2e8f0;
        border-right: 1px solid #cbd5e1;
    }

    /* Title Block Halaman Awal */
    .eng-header {
        background-color: #ffffff;
        border: 1px solid #cbd5e1;
        border-top: 4px solid #1e3a5f;
        border-radius: 4px;
        padding: 1.75rem 2rem;
        margin-bottom: 1.5rem;
    }
    .eng-meta {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        font-weight: 600;
        color: #1e3a5f;
        letter-spacing: 0.6px;
        text-transform: uppercase;
        margin-bottom: 0.45rem;
    }
    .eng-title {
        font-size: 1.75rem;
        font-weight: 700;
        color: #0f172a;
        margin: 0 0 0.4rem 0;
        line-height: 1.25;
    }
    .eng-desc {
        font-size: 0.94rem;
        color: #475569;
        margin: 0;
        line-height: 1.55;
        max-width: 920px;
    }

    /* Kartu Pemilihan Modul */
    .spec-card {
        background-color: #ffffff;
        border: 1px solid #cbd5e1;
        border-left: 4px solid #1e3a5f;
        border-radius: 4px;
        padding: 1.4rem 1.6rem;
        margin-bottom: 0.75rem;
        min-height: 235px;
    }
    .spec-card-alt {
        border-left-color: #334155;
    }
    .spec-code {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.74rem;
        font-weight: 600;
        color: #64748b;
        text-transform: uppercase;
        margin-bottom: 0.3rem;
    }
    .spec-card h3 {
        margin: 0 0 0.6rem 0;
        font-size: 1.18rem;
        font-weight: 700;
        color: #0f172a;
    }
    .spec-card p {
        margin: 0 0 0.9rem 0;
        font-size: 0.9rem;
        color: #334155;
        line-height: 1.5;
    }
    .spec-list {
        margin: 0;
        padding-left: 1.1rem;
        font-size: 0.85rem;
        color: #475569;
        line-height: 1.6;
    }

    /* Header Halaman Modul */
    .module-banner {
        background-color: #ffffff;
        border: 1px solid #cbd5e1;
        border-left: 4px solid #1e3a5f;
        border-radius: 4px;
        padding: 1.1rem 1.5rem;
        margin-bottom: 1.2rem;
    }
    .module-banner h2 {
        margin: 0 0 0.25rem 0;
        font-size: 1.4rem;
        font-weight: 700;
        color: #0f172a;
    }
    .module-banner p {
        margin: 0;
        font-size: 0.86rem;
        color: #475569;
    }

    /* Kotak Evaluasi Teknis */
    .eval-pass {
        background-color: #f0fdf4;
        border: 1px solid #86efac;
        border-left: 4px solid #15803d;
        border-radius: 4px;
        padding: 1.1rem 1.25rem;
        color: #14532d;
        font-size: 0.9rem;
        line-height: 1.55;
    }
    .eval-fail {
        background-color: #fef2f2;
        border: 1px solid #fca5a5;
        border-left: 4px solid #b91c1c;
        border-radius: 4px;
        padding: 1.1rem 1.25rem;
        color: #7f1d1d;
        font-size: 0.9rem;
        line-height: 1.55;
    }
    .eval-title {
        font-weight: 700;
        font-size: 0.98rem;
        margin-bottom: 0.5rem;
        text-transform: uppercase;
        letter-spacing: 0.3px;
    }

    /* Metrik & Tabel */
    [data-testid="stMetric"] {
        background-color: #ffffff;
        border: 1px solid #cbd5e1;
        border-radius: 4px;
        padding: 0.85rem 1rem;
    }
    [data-testid="stMetricValue"] {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.35rem !important;
        font-weight: 600;
        color: #0f172a;
    }
    .stButton > button {
        border-radius: 4px;
        font-weight: 600;
        font-size: 0.88rem;
    }
    .stDownloadButton > button {
        border-radius: 4px;
        font-weight: 600;
        font-size: 0.88rem;
    }
    .footer-note {
        background-color: #ffffff;
        border: 1px solid #cbd5e1;
        border-radius: 4px;
        padding: 0.9rem 1.2rem;
        font-size: 0.84rem;
        color: #475569;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# =========================================================
# 2. INISIALISASI SESSION STATE & NAVIGASI
# =========================================================
if "halaman" not in st.session_state:
    st.session_state.halaman = "beranda"
if "riwayat_jph" not in st.session_state:
    st.session_state.riwayat_jph = []
if "riwayat_jpm" not in st.session_state:
    st.session_state.riwayat_jpm = []


def pindah_halaman(tujuan):
    st.session_state.halaman = tujuan


def tampilkan_navigasi_atas(aktif):
    col_nav1, col_nav2, col_nav3, col_spacer = st.columns([1.2, 1.5, 1.7, 3.6])
    with col_nav1:
        st.button(
            "Halaman Utama",
            on_click=pindah_halaman,
            args=("beranda",),
            use_container_width=True,
        )
    with col_nav2:
        st.button(
            "Modul 01: JPH",
            type="primary" if aktif == "jph" else "secondary",
            on_click=pindah_halaman,
            args=("jph",),
            use_container_width=True,
        )
    with col_nav3:
        st.button(
            "Modul 02: JPM",
            type="primary" if aktif == "jpm" else "secondary",
            on_click=pindah_halaman,
            args=("jpm",),
            use_container_width=True,
        )
    st.markdown("<hr style='margin:0.6rem 0 1rem 0; border-color:#cbd5e1;'>", unsafe_allow_html=True)


# =========================================================
# 3. SIMULASI SKEMATIK TEKNIS (HTML5 SVG)
# =========================================================
def render_jph_smooth_anim(jht, jhf, jph_total, jph_lapangan):
    max_dist = max(jph_total * 1.18, jph_lapangan * 1.15, 50.0)
    width = 920
    height = 225
    margin_x = 60

    def to_x(meter):
        return margin_x + (meter / max_dist) * (width - 2 * margin_x)

    x_start = to_x(0)
    x_jht = to_x(jht)
    x_stop = to_x(jph_total)
    x_lap = to_x(jph_lapangan)
    jarak_gerak_px = x_stop - x_start

    html_code = f"""
    <div style="background:#ffffff; border-radius:4px; padding:14px; border:1px solid #cbd5e1; font-family:'Inter', sans-serif;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
            <span style="font-size:12.5px; color:#0f172a; font-weight:600; letter-spacing:0.2px;">
                DIAGRAM KINEMATIKA PENGEREMAN (SKALA PROPORSIONAL)
            </span>
            <button onclick="playJPH()" style="background:#1e3a5f; color:#ffffff; border:none; padding:5px 14px; border-radius:3px; cursor:pointer; font-size:12px; font-weight:600;">
                Ulangi Simulasi
            </button>
        </div>
        <svg viewBox="0 0 {width} {height}" style="width:100%; height:auto; display:block; background:#f8fafc; border:1px solid #e2e8f0;">
            <line x1="25" y1="55" x2="{width - 25}" y2="55" stroke="#e2e8f0" stroke-width="1"/>
            <line x1="25" y1="185" x2="{width - 25}" y2="185" stroke="#e2e8f0" stroke-width="1"/>

            <rect x="25" y="84" width="{width - 50}" height="52" fill="#cbd5e1" stroke="#64748b" stroke-width="1.2"/>
            <line x1="30" y1="110" x2="{width - 30}" y2="110" stroke="#475569" stroke-width="1.5" stroke-dasharray="10,7"/>

            <line x1="{x_start}" y1="150" x2="{x_start}" y2="166" stroke="#1e3a5f" stroke-width="1.5"/>
            <line x1="{x_jht}" y1="150" x2="{x_jht}" y2="166" stroke="#1e3a5f" stroke-width="1.5"/>
            <line x1="{x_stop}" y1="150" x2="{x_stop}" y2="166" stroke="#1e3a5f" stroke-width="1.5"/>

            <line x1="{x_start}" y1="158" x2="{x_jht}" y2="158" stroke="#1e3a5f" stroke-width="2"/>
            <text x="{(x_start + x_jht)/2}" y="176" text-anchor="middle" fill="#1e3a5f" font-size="11" font-weight="600">Jht = {jht:.2f} m</text>

            <line x1="{x_jht}" y1="158" x2="{x_stop}" y2="158" stroke="#b45309" stroke-width="2"/>
            <text x="{(x_jht + x_stop)/2}" y="176" text-anchor="middle" fill="#b45309" font-size="11" font-weight="600">Jhf = {jhf:.2f} m</text>

            <line x1="{x_lap}" y1="22" x2="{x_lap}" y2="202" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="5,4"/>
            <text x="{min(x_lap + 6, width - 155)}" y="36" fill="#b91c1c" font-size="11" font-weight="600">Batas Lapangan: {jph_lapangan:.1f} m</text>

            <g transform="translate({x_stop}, 110)">
                <rect x="-5" y="-12" width="10" height="24" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.8"/>
                <line x1="-5" y1="-12" x2="5" y2="12" stroke="#b91c1c" stroke-width="1.5"/>
                <line x1="5" y1="-12" x2="-5" y2="12" stroke="#b91c1c" stroke-width="1.5"/>
                <text x="0" y="-19" text-anchor="middle" fill="#b91c1c" font-size="11" font-weight="600">Titik Henti ({jph_total:.2f} m)</text>
            </g>

            <g id="carJPH" transform="translate({x_start}, 110)">
                <rect x="-24" y="-10" width="48" height="20" rx="2" fill="#1e3a5f" stroke="#0f172a" stroke-width="1"/>
                <rect x="6" y="-8" width="10" height="16" fill="#93c5fd"/>
                <text x="-7" y="3" text-anchor="middle" fill="#ffffff" font-size="8.5" font-weight="600">KEND.</text>
            </g>
        </svg>
    </div>

    <script>
        let animIdJPH = null;
        function playJPH() {{
            if (animIdJPH) cancelAnimationFrame(animIdJPH);
            const car = document.getElementById("carJPH");
            const duration = 2300;
            const startTime = performance.now();
            const startX = {x_start};
            const deltaX = {jarak_gerak_px};

            function step(now) {{
                const elapsed = now - startTime;
                const t = Math.min(elapsed / duration, 1);
                const ease = 1 - Math.pow(1 - t, 2.2);
                const curX = startX + deltaX * ease;
                car.setAttribute("transform", `translate(${{curX}}, 110)`);
                if (t < 1) {{
                    animIdJPH = requestAnimationFrame(step);
                }}
            }}
            animIdJPH = requestAnimationFrame(step);
        }}
        playJPH();
    </script>
    """
    components.html(html_code, height=285)


def render_jpm_smooth_anim(d1, d2, d3, d4, jpm_total):
    total_span = max(jpm_total * 1.08, 100.0)
    width = 920
    height = 270
    margin_x = 55

    def to_x(meter):
        return margin_x + (meter / total_span) * (width - 2 * margin_x)

    x0 = to_x(0)
    x_d1 = to_x(d1)
    x_d12 = to_x(d1 + d2)
    x_d123 = to_x(d1 + d2 + d3)
    x_end = to_x(jpm_total)

    xb_start = to_x(d1 * 0.65)
    xb_end = to_x(d1 + d2 * 0.55)

    html_code = f"""
    <div style="background:#ffffff; border-radius:4px; padding:14px; border:1px solid #cbd5e1; font-family:'Inter', sans-serif;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
            <span style="font-size:12.5px; color:#0f172a; font-weight:600; letter-spacing:0.2px;">
                DIAGRAM MANUVER MENDAHULUI 2-LAJUR 2-ARAH (SKALA PROPORSIONAL)
            </span>
            <button onclick="playJPM()" style="background:#1e3a5f; color:#ffffff; border:none; padding:5px 14px; border-radius:3px; cursor:pointer; font-size:12px; font-weight:600;">
                Ulangi Simulasi
            </button>
        </div>
        <svg viewBox="0 0 {width} {height}" style="width:100%; height:auto; display:block; background:#f8fafc; border:1px solid #e2e8f0;">
            <rect x="25" y="72" width="{width - 50}" height="96" fill="#cbd5e1" stroke="#475569" stroke-width="1.3"/>
            <line x1="25" y1="120" x2="{width - 25}" y2="120" stroke="#1e293b" stroke-width="1.8" stroke-dasharray="11,8"/>

            <line x1="{x_d123}" y1="40" x2="{x_d123}" y2="56" stroke="#b91c1c" stroke-width="1.5"/>
            <line x1="{x_end}" y1="40" x2="{x_end}" y2="56" stroke="#b91c1c" stroke-width="1.5"/>
            <line x1="{x_d123}" y1="48" x2="{x_end}" y2="48" stroke="#b91c1c" stroke-width="2"/>
            <text x="{(x_d123 + x_end)/2}" y="35" text-anchor="middle" fill="#b91c1c" font-size="11" font-weight="600">d4 = {d4:.2f} m</text>

            <line x1="{x0}" y1="186" x2="{x0}" y2="202" stroke="#1e3a5f" stroke-width="1.5"/>
            <line x1="{x_d1}" y1="186" x2="{x_d1}" y2="202" stroke="#1e3a5f" stroke-width="1.5"/>
            <line x1="{x_d12}" y1="186" x2="{x_d12}" y2="202" stroke="#1e3a5f" stroke-width="1.5"/>
            <line x1="{x_d123}" y1="186" x2="{x_<line x1="{x_d123}" y1="186" x2="{x_d123}" y2="202" stroke="#1e3a5f" stroke-width="1.5"/>

            <line x1="{x0}" y1="194" x2="{x_d1}" y2="194" stroke="#1e3a5f" stroke-width="2"/>
            <text x="{(x0 + x_d1)/2}" y="214" text-anchor="middle" fill="#1e3a5f" font-size="11" font-weight="600">d1 = {d1:.1f} m</text>

            <line x1="{x_d1}" y1="194" x2="{x_d12}" y2="194" stroke="#15803d" stroke-width="2"/>
            <text x="{(x_d1 + x_d12)/2}" y="214" text-anchor="middle" fill="#15803d" font-size="11" font-weight="600">d2 = {d2:.1f} m</text>

            <line x1="{x_d12}" y1="194" x2="{x_d123}" y2="194" stroke="#b45309" stroke-width="2"/>
            <text x="{(x_d12 + x_d123)/2}" y="214" text-anchor="middle" fill="#b45309" font-size="11" font-weight="600">d3 = {d3:.1f} m</text>

            <g id="carB" transform="translate({xb_start}, 144)">
                <rect x="-24" y="-9" width="48" height="18" rx="2" fill="#475569" stroke="#0f172a" stroke-width="1"/>
                <text x="0" y="3" text-anchor="middle" fill="#ffffff" font-size="8.5" font-weight="600">KEND. B</text>
            </g>

            <g id="carC" transform="translate({x_end}, 96)">
                <rect x="-24" y="-9" width="48" height="18" rx="2" fill="#b91c1c" stroke="#450a0a" stroke-width="1"/>
                <text x="0" y="3" text-anchor="middle" fill="#ffffff" font-size="8.5" font-weight="600">KEND. C</text>
            </g>

            <g id="carA" transform="translate({x0}, 144)">
                <rect x="-24" y="-9" width="48" height="18" rx="2" fill="#1e3a5f" stroke="#0f172a" stroke-width="1"/>
                <text x="0" y="3" text-anchor="middle" fill="#ffffff" font-size="8.5" font-weight="600">KEND. A</text>
            </g>
        </svg>
    </div>

    <script>
        let animIdJPM = null;
        function playJPM() {{
            if (animIdJPM) cancelAnimationFrame(animIdJPM);
            const carA = document.getElementById("carA");
            const carB = document.getElementById("carB");
            const carC = document.getElementById("carC");

            const duration = 3400;
            const startTime = performance.now();

            const xA0 = {x0};
            const xAEnd = {x_d12};
            const xD1 = {x_d1};
            const xB0 = {xb_start};
            const xBEnd = {xb_end};
            const xC0 = {x_end};
            const xCEnd = {x_d123};

            const turnOutEnd = xA0 + (xD1 - xA0) * 0.65;
            const mergeStart = xAEnd - (xD1 - xA0) * 0.65;

            function step(now) {{
                const elapsed = now - startTime;
                const p = Math.min(elapsed / duration, 1);

                const curXA = xA0 + p * (xAEnd - xA0);
                let curYA = 144;
                if (curXA < turnOutEnd && turnOutEnd > xA0) {{
                    const r = (curXA - xA0) / (turnOutEnd - xA0);
                    curYA = 144 - r * 48;
                }} else if (curXA > mergeStart && xAEnd > mergeStart) {{
                    const r = (curXA - mergeStart) / (xAEnd - mergeStart);
                    curYA = 96 + r * 48;
                }} else {{
                    curYA = 96;
                }}

                const curXB = xB0 + p * (xBEnd - xB0);
                const curXC = xC0 - p * (xC0 - xCEnd);

                carA.setAttribute("transform", `translate(${{curXA}}, ${{curYA}})`);
                carB.setAttribute("transform", `translate(${{curXB}}, 144)`);
                carC.setAttribute("transform", `translate(${{curXC}}, 96)`);

                if (p < 1) {{
                    animIdJPM = requestAnimationFrame(step);
                }}
            }}
            animIdJPM = requestAnimationFrame(step);
        }}
        playJPM();
    </script>
    """
    components.html(html_code, height=330)


# =========================================================
# 4. HALAMAN UTAMA (PEMILIHAN MODUL)
# =========================================================
def halaman_beranda():
    st.markdown(
        """
        <div class="eng-header">
            <div class="eng-meta">ACUAN STANDAR: PEDOMAN DESAIN GEOMETRIK JALAN (PDGJ) — BINA MARGA 2021</div>
            <h1 class="eng-title">SIPANDANG — Sistem Perhitungan Jarak Pandang Geometrik Jalan</h1>
            <p class="eng-desc">
                Perangkat bantu analisis perencanaan geometrik jalan raya yang dibatasi pada perhitungan
                <b>Jarak Pandang Henti (JPH)</b> dan <b>Jarak Pandang Mendahului (JPM)</b>.
                Pilih modul perhitungan di bawah ini untuk memulai lembar kerja analisis.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_jph, col_jpm = st.columns(2, gap="large")

    with col_jph:
        st.markdown(
            """
            <div class="spec-card">
                <div class="spec-code">MODUL 01 // STOPPING SIGHT DISTANCE</div>
                <h3>Jarak Pandang Henti (JPH)</h3>
                <p>
                    Menentukan jarak minimum yang diperlukan pengemudi untuk menghentikan kendaraan
                    dengan aman setelah melihat rintangan pada lajur lalu lintas.
                </p>
                <ul class="spec-list">
                    <li><b>Parameter Input:</b> Kecepatan Rencana (VR), Kelandaian (G%), Waktu Tanggap (t), Perlambatan (a).</li>
                    <li><b>Keluaran Teknis:</b> Jarak tanggap (Jht), jarak pengereman (Jhf), pembulatan desain, dan kapasitas kecepatan aman lapangan.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button(
            "Buka Modul Perhitungan JPH",
            type="primary",
            on_click=pindah_halaman,
            args=("jph",),
            use_container_width=True,
        )

    with col_jpm:
        st.markdown(
            """
            <div class="spec-card spec-card-alt">
                <div class="spec-code">MODUL 02 // PASSING SIGHT DISTANCE</div>
                <h3>Jarak Pandang Mendahului (JPM)</h3>
                <p>
                    Menentukan jarak pandang minimum pada jalan 2-lajur 2-arah untuk mendahului
                    kendaraan yang bergerak lebih lambat secara aman terhadap arus berlawanan.
                </p>
                <ul class="spec-list">
                    <li><b>Parameter Input:</b> Kecepatan kendaraan mendahului (v) dan selisih kecepatan kendaraan lambat (m).</li>
                    <li><b>Keluaran Teknis:</b> Regresi parameter empiris (t1, t2, a, d3), komponen jarak (d1–d4), serta penentuan zona marka jalan.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button(
            "Buka Modul Perhitungan JPM",
            type="primary",
            on_click=pindah_halaman,
            args=("jpm",),
            use_container_width=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        """
        <div class="footer-note">
            <b>Keterangan Operasional:</b> Setiap modul dilengkapi lembar substitusi rumus bertahap, diagram kinematika kendaraan berbasis vektor,
            tabel rekapitulasi multi-skenario, serta fitur ekspor lembar kerja ke format <code>.xlsx</code>.
        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# 5. MODUL 01: JARAK PANDANG HENTI (JPH)
# =========================================================
def modul_jph():
    tampilkan_navigasi_atas("jph")

    st.markdown(
        """
        <div class="module-banner">
            <h2>Modul 01 — Perhitungan Jarak Pandang Henti (JPH)</h2>
            <p>Metode Perhitungan Jarak Pandang Henti Berdasarkan Pedoman Desain Geometrik Jalan (Bina Marga 2021)</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.sidebar.subheader("Parameter Input (JPH)")
    vr = st.sidebar.number_input("Kecepatan Rencana (VR) [km/jam]", min_value=20, max_value=120, value=80, step=5)
    g_percent = st.sidebar.number_input("Kelandaian Memanjang Jalan (G) [%]", min_value=-15.0, max_value=15.0, value=-0.63, step=0.1, format="%.2f")
    jph_lapangan = st.sidebar.number_input("Jarak Pandang Eksisting Lapangan [m]", min_value=0.0, value=150.0, step=5.0)

    with st.sidebar.expander("Parameter Tetapan Bina Marga 2021"):
        t_reaksi = st.number_input("Waktu Tanggap / Reaksi (t) [detik]", min_value=1.0, max_value=5.0, value=2.5, step=0.1)
        a_decel = st.number_input("Perlambatan Desain (a) [m/detik²]", min_value=1.0, max_value=10.0, value=3.4, step=0.1)
        g_grav = 9.81

    g_decimal = g_percent / 100.0
    v_ms = 0.278 * vr
    jht = v_ms * t_reaksi
    f_eq = a_decel / g_grav
    denom = f_eq + g_decimal

    if denom <= 0:
        st.error("Kombinasi kelandaian turunan melampaui nilai koefisien gesek memanjang (f + G <= 0). Kendaraan tidak dapat berhenti.")
        st.stop()

    jhf = (vr**2) / (254 * denom)
    jph_total = jht + jhf
    jph_pembulatan_atas = math.ceil(jph_total)
    jph_pembulatan_5m = math.ceil(jph_total / 5.0) * 5

    selisih_jph = jph_lapangan - jph_total
    rasio_kecukupan = (jph_lapangan / jph_total) * 100.0 if jph_total > 0 else 0.0
    status_aman = "AMAN" if jph_lapangan >= jph_total else "TIDAK AMAN"

    coef_a = 1.0 / (254.0 * denom)
    coef_b = 0.278 * t_reaksi
    v_maks_aman = (-coef_b + math.sqrt(coef_b**2 + 4.0 * coef_a * jph_lapangan)) / (2.0 * coef_a)

    st.subheader("1. Ringkasan Hasil Perhitungan")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(
            label="Jarak Tanggap (Jht)",
            value=f"{jht:.2f} m",
            delta=f"Proporsi: {(jht / jph_total) * 100:.1f}%",
            delta_color="off",
        )
    with col2:
        st.metric(
            label="Jarak Pengereman (Jhf)",
            value=f"{jhf:.2f} m",
            delta=f"Proporsi: {(jhf / jph_total) * 100:.1f}%",
            delta_color="off",
        )
    with col3:
        st.metric(
            label="Total JPH Teoritis",
            value=f"{jph_total:.2f} m",
            delta=f"Desain: {jph_pembulatan_atas} m (5m: {jph_pembulatan_5m} m)",
            delta_color="off",
        )
    with col4:
        st.metric(
            label="Selisih Terhadap Lapangan",
            value=f"{selisih_jph:+.2f} m",
            delta=f"Rasio: {rasio_kecukupan:.1f}% ({status_aman})",
            delta_color="normal" if status_aman == "AMAN" else "inverse",
        )

    if st.button("Simpan Hasil JPH ke Tabel Rekapitulasi", type="primary"):
        st.session_state.riwayat_jph.append({
            "Kecepatan (km/jam)": vr,
            "Kelandaian (%)": g_percent,
            "Koef. Gesek (f)": round(f_eq, 3),
            "Jarak Tanggap (m)": round(jht, 2),
            "Jarak Pengereman (m)": round(jhf, 2),
            "JPH Teoritis (m)": round(jph_total, 2),
            "Pembulatan Desain (m)": jph_pembulatan_atas,
            "Pembulatan 5m (m)": jph_pembulatan_5m,
            "Jarak Lapangan (m)": jph_lapangan,
            "Selisih (m)": round(selisih_jph, 2),
            "Status": status_aman,
        })
        st.toast("Data JPH ditambahkan ke tabel rekapitulasi.")

    st.markdown("---")

    st.subheader("2. Rincian Parameter & Substitusi Rumus")
    col_det1, col_det2 = st.columns([1.15, 1], gap="large")

    with col_det1:
        st.markdown("**Substitusi Persamaan:**")
        st.latex(rf"f = \frac{{a}}{{g}} = \frac{{{a_decel:.2f}}}{{{g_grav:.2f}}} = {f_eq:.4f} \quad ; \quad G = \frac{{{g_percent:+.2f}\%}}{{100}} = {g_decimal:+.4f}")
        st.latex(rf"J_{{ht}} = 0,278 \cdot V_R \cdot t = 0,278 \times {vr} \times {t_reaksi:.1f} = \mathbf{{{jht:.2f}\text{{ m}}}}")
        st.latex(rf"J_{{hf}} = \frac{{V_R^2}}{{254 \cdot (f + G)}} = \frac{{{vr}^2}}{{254 \times ({f_eq:.4f} {g_decimal:+.4f})}} = \mathbf{{{jhf:.2f}\text{{ m}}}}")
        st.latex(rf"JPH_{{teoritis}} = J_{{ht}} + J_{{hf}} = {jht:.2f} + {jhf:.2f} = \mathbf{{{jph_total:.2f}\text{{ m}}}}")

    with col_det2:
        st.markdown("**Ikhtisar Parameter & Pembulatan Desain:**")
        df_ringkas_jph = pd.DataFrame({
            "Parameter / Keluaran": [
                "Kecepatan Rencana (VR)",
                "Kecepatan Konversi (0,278 × VR)",
                "Kelandaian Jalan (G)",
                "Faktor Gesek + Kelandaian (f + G)",
                "JPH Teoritis (Hasil Hitung)",
                "JPH Desain (Pembulatan ke Atas)",
                "JPH Desain Praktis (Kelipatan 5 m)",
                "Kecepatan Maksimum Aman Eksisting",
            ],
            "Nilai": [
                f"{vr} km/jam",
                f"{v_ms:.2f} m/detik",
                f"{g_percent:+.2f}% ({'Tanjakan' if g_percent > 0 else 'Turunan' if g_percent < 0 else 'Datar'})",
                f"{denom:.4f}",
                f"{jph_total:.2f} m",
                f"{jph_pembulatan_atas} m",
                f"{jph_pembulatan_5m} m",
                f"{v_maks_aman:.1f} km/jam",
            ],
        })
        st.dataframe(df_ringkas_jph.set_index("Parameter / Keluaran"), use_container_width=True)

    st.markdown("---")

    st.subheader("3. Evaluasi Teknis & Grafik Komposisi Jarak")
    col_eval1, col_eval2 = st.columns([1, 1], gap="large")
    with col_eval1:
        if status_aman == "AMAN":
            st.markdown(
                f"""
                <div class="eval-pass">
                    <div class="eval-title">Hasil Evaluasi: Memenuhi Syarat — Aman ({rasio_kecukupan:.1f}%)</div>
                    <ul style="margin:0; padding-left:1.2rem;">
                        <li><b>Jarak Pandang Lapangan:</b> {jph_lapangan:.2f} m</li>
                        <li><b>JPH Minimum Teoritis:</b> {jph_total:.2f} m (Desain Bulat: {jph_pembulatan_atas} m)</li>
                        <li><b>Selisih Kelebihan Jarak:</b> +{selisih_jph:.2f} m di atas kebutuhan minimum</li>
                        <li><b>Kapasitas Kecepatan Aman Maksimum:</b> hingga {v_maks_aman:.1f} km/jam</li>
                    </ul>
                    <p style="margin:0.65rem 0 0 0;">
                        Ruang bebas pandang eksisting mencukupi kebutuhan jarak henti pada kecepatan rencana {vr} km/jam.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"""
                <div class="eval-fail">
                    <div class="eval-title">Hasil Evaluasi: Tidak Memenuhi Syarat ({rasio_kecukupan:.1f}%)</div>
                    <ul style="margin:0; padding-left:1.2rem;">
                        <li><b>Jarak Pandang Lapangan:</b> {jph_lapangan:.2f} m</li>
                        <li><b>JPH Minimum Teoritis:</b> {jph_total:.2f} m (Desain Bulat: {jph_pembulatan_atas} m)</li>
                        <li><b>Selisih Kekurangan Jarak:</b> {selisih_jph:.2f} m dari kebutuhan minimum</li>
                        <li><b>Batas Kecepatan Aman Eksisting:</b> maksimal {v_maks_aman:.1f} km/jam</li>
                    </ul>
                    <p style="margin:0.65rem 0 0 0;">
                        <b>Tindakan Teknis:</b> Bebaskan penghalang pandang minimal {abs(selisih_jph):.2f} m atau tetapkan batas kecepatan operasional maksimal {math.floor(v_maks_aman / 5) * 5} km/jam.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with col_eval2:
        fig_bar, ax_bar = plt.subplots(figsize=(6, 2.8))
        ax_bar.barh(["JPH Desain"], [jht], color="#1e3a5f", height=0.45, label=f"Jht (Tanggap): {jht:.1f} m")
        ax_bar.barh(["JPH Desain"], [jhf], left=[jht], color="#b45309", height=0.45, label=f"Jhf (Rem): {jhf:.1f} m")
        ax_bar.set_xlabel("Jarak (meter)", fontsize=9)
        ax_bar.set_xlim(0, max(jph_total * 1.28, jph_lapangan * 1.18))
        ax_bar.axvline(x=jph_lapangan, color="#b91c1c", linestyle="--", linewidth=1.8, label=f"Lapangan: {jph_lapangan:.0f} m")
        ax_bar.grid(axis="x", linestyle=":", alpha=0.6)
        ax_bar.spines["top"].set_visible(False)
        ax_bar.spines["right"].set_visible(False)
        ax_bar.legend(loc="upper right", fontsize=8, frameon=True)
        plt.tight_layout()
        st.pyplot(fig_bar, use_container_width=True)
        plt.close(fig_bar)

    st.markdown("---")

    st.subheader("4. Simulasi Kinematika Pengereman Kendaraan")
    render_jph_smooth_anim(jht, jhf, jph_total, jph_lapangan)

    st.markdown("---")

    st.subheader("5. Tabel Rekapitulasi & Ekspor Data JPH")
    if len(st.session_state.riwayat_jph) > 0:
        df_jph = pd.DataFrame(st.session_state.riwayat_jph)
        st.dataframe(df_jph, use_container_width=True)
        buffer = io.BytesIO()
        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            df_jph.to_excel(writer, index=False, sheet_name="Rekap JPH")

        col_btn1, col_btn2 = st.columns([1.4, 4])
        with col_btn1:
            st.download_button(
                "Unduh Rekap Excel (.xlsx)",
                data=buffer.getvalue(),
                file_name="Rekap_JPH.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
        with col_btn2:
            if st.button("Kosongkan Tabel JPH"):
                st.session_state.riwayat_jph = []
                st.rerun()
    else:
        st.caption("Belum ada data tersimpan. Tekan tombol 'Simpan Hasil JPH ke Tabel Rekapitulasi' di bagian atas untuk menambahkan baris data.")


# =========================================================
# 6. MODUL 02: JARAK PANDANG MENDAHULUI (JPM)
# =========================================================
def modul_jpm():
    tampilkan_navigasi_atas("jpm")

    st.markdown(
        """
        <div class="module-banner">
            <h2>Modul 02 — Perhitungan Jarak Pandang Mendahului (JPM)</h2>
            <p>Metode Perhitungan JPM Jalan 2-Lajur 2-Arah Berdasarkan Pedoman Desain Geometrik Jalan (Bina Marga 2021)</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.subheader("1. Parameter Input Kecepatan")
        v = st.number_input("Kecepatan Kendaraan Mendahului (v) [km/jam]", min_value=30.0, max_value=120.0, value=80.0, step=5.0)
        m = st.number_input("Selisih Kecepatan Kendaraan Lambat (m) [km/jam]", min_value=10.0, max_value=25.0, value=15.0, step=1.0)
        v_lambat = v - m

        t1_auto = 2.12 + (0.026 * v)
        t2_auto = 6.56 + (0.052 * v)
        a_auto = 2.05 + (0.0035 * v)
        d3_auto = 10.0 + (0.6 * v)

        st.caption(f"Kecepatan kendaraan yang didahului (v - m) = {v_lambat:.1f} km/jam. Parameter empiris dihitung otomatis melalui persamaan regresi linier.")

        with st.expander("Penyesuaian Manual Parameter Empiris"):
            t1 = st.number_input("Waktu Manuver Awal t1 [detik]", value=round(t1_auto, 2), step=0.1)
            t2 = st.number_input("Waktu di Lajur Lawan t2 [detik]", value=round(t2_auto, 2), step=0.1)
            a = st.number_input("Percepatan Rata-rata a [km/jam/detik]", value=round(a_auto, 2), step=0.05)
            d3 = st.number_input("Jarak Bebas Aman d3 [meter]", value=round(d3_auto, 2), step=5.0)

    with col2:
        st.subheader("Persamaan Regresi Empiris (Bina Marga 2021)")
        st.markdown("Hubungan parameter waktu, percepatan, dan jarak bebas terhadap kecepatan ($V$):")
        st.latex(r"t_1 = 2.12 + 0.026 \cdot V")
        st.latex(r"t_2 = 6.56 + 0.052 \cdot V")
        st.latex(r"a = 2.05 + 0.0035 \cdot V")
        st.latex(r"d_3 = 10 + 0.6 \cdot V")

    st.markdown("---")

    d1 = 0.278 * t1 * (v - m + (a * t1 / 2.0))
    d2 = 0.278 * v * t2
    d4 = (2.0 / 3.0) * d2
    jpm_total = d1 + d2 + d3 + d4
    jpm_pembulatan_atas = math.ceil(jpm_total)
    jpm_pembulatan_5m = math.ceil(jpm_total / 5.0) * 5

    st.subheader("2. Ringkasan Komponen Jarak Pandang Mendahului")
    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("d1 (Manuver Awal)", f"{d1:.2f} m", delta=f"{(d1 / jpm_total) * 100:.1f}%", delta_color="off")
    m2.metric("d2 (Lajur Lawan)", f"{d2:.2f} m", delta=f"{(d2 / jpm_total) * 100:.1f}%", delta_color="off")
    m3.metric("d3 (Jarak Bebas)", f"{d3:.2f} m", delta=f"{(d3 / jpm_total) * 100:.1f}%", delta_color="off")
    m4.metric("d4 (Arus Lawan)", f"{d4:.2f} m", delta=f"{(d4 / jpm_total) * 100:.1f}%", delta_color="off")
    m5.metric("Total JPM Teoritis", f"{jpm_total:.2f} m", delta=f"Desain: {jpm_pembulatan_atas} m (5m: {jpm_pembulatan_5m} m)", delta_color="off")

    st.markdown("---")

    st.subheader("3. Rincian Parameter Empiris & Substitusi Rumus")
    col_rincian1, col_rincian2 = st.columns([1.05, 1.15], gap="large")

    with col_rincian1:
        st.markdown("**Parameter Empiris Terhitung:**")
        df_param_empiris = pd.DataFrame({
            "Parameter": [
                "t1 (Waktu tanggap & manuver awal)",
                "t2 (Waktu kendaraan di lajur lawan)",
                "a (Percepatan rata-rata)",
                "d3 (Jarak bebas aman akhir)",
            ],
            "Hasil Regresi": [
                f"{t1_auto:.3f} detik",
                f"{t2_auto:.3f} detik",
                f"{a_auto:.4f} km/jam/dtk",
                f"{d3_auto:.2f} m",
            ],
            "Nilai Aktif": [
                f"{t1:.2f} detik",
                f"{t2:.2f} detik",
                f"{a:.2f} km/jam/dtk",
                f"{d3:.2f} m",
            ],
        })
        st.dataframe(df_param_empiris.set_index("Parameter"), use_container_width=True)

        st.markdown("**Pembulatan Nilai Desain JPM:**")
        df_bulat_jpm = pd.DataFrame({
            "Kategori Keluaran": [
                "Total JPM Teoritis (d1 + d2 + d3 + d4)",
                "JPM Desain (Pembulatan ke Atas)",
                "JPM Desain Praktis (Kelipatan 5 m)",
            ],
            "Nilai": [
                f"{jpm_total:.2f} m",
                f"{jpm_pembulatan_atas} m",
                f"{jpm_pembulatan_5m} m",
            ],
        })
        st.dataframe(df_bulat_jpm.set_index("Kategori Keluaran"), use_container_width=True)

    with col_rincian2:
        st.markdown("**Substitusi Persamaan Tiap Komponen:**")
        st.latex(rf"d_1 = 0,278 \cdot t_1 \cdot \left(v - m + \frac{{a \cdot t_1}}{{2}}\right) = 0,278 \times {t1:.2f} \times \left({v:.0f} - {m:.0f} + \frac{{{a:.2f} \times {t1:.2f}}}{{2}}\right) = \mathbf{{{d1:.2f}\text{{ m}}}}")
        st.latex(rf"d_2 = 0,278 \cdot v \cdot t_2 = 0,278 \times {v:.0f} \times {t2:.2f} = \mathbf{{{d2:.2f}\text{{ m}}}}")
        st.latex(rf"d_3 = \mathbf{{{d3:.2f}\text{{ m}}}} \quad \text{{(jarak bebas aman antara kendaraan A dan C)}}")
        st.latex(rf"d_4 = \frac{{2}}{{3}} \cdot d_2 = \frac{{2}}{{3}} \times {d2:.2f} = \mathbf{{{d4:.2f}\text{{ m}}}}")
        st.latex(rf"JPM_{{teoritis}} = {d1:.2f} + {d2:.2f} + {d3:.2f} + {d4:.2f} = \mathbf{{{jpm_total:.2f}\text{{ m}}}}")

    df_jpm_komponen = pd.DataFrame({
        "Komponen Geometrik": [
            "d1 (Jarak Persepsi & Manuver Awal)",
            "d2 (Jarak Berada di Lajur Lawan)",
            "d3 (Jarak Bebas Aman)",
            "d4 (Jarak Tempuh Kendaraan Berlawanan)",
        ],
        "Parameter Terkait": [
            f"t1 = {t1:.2f} s, a = {a:.2f} km/jam/s, v-m = {v_lambat:.1f} km/jam",
            f"t2 = {t2:.2f} s, v = {v:.1f} km/jam",
            f"Empiris pada v = {v:.1f} km/jam",
            "2/3 × d2",
        ],
        "Nilai (m)": [round(d1, 2), round(d2, 2), round(d3, 2), round(d4, 2)],
        "Proporsi (%)": [
            round((d1 / jpm_total) * 100, 1),
            round((d2 / jpm_total) * 100, 1),
            round((d3 / jpm_total) * 100, 1),
            round((d4 / jpm_total) * 100, 1),
        ],
    })
    st.dataframe(df_jpm_komponen.set_index("Komponen Geometrik"), use_container_width=True)

    st.markdown("---")

    st.subheader("4. Simulasi Kinematika Manuver Mendahului")
    render_jpm_smooth_anim(d1, d2, d3, d4, jpm_total)

    st.markdown("---")

    st.subheader("5. Evaluasi Lapangan & Penetapan Marka Jalan")
    jarak_lapangan = st.number_input("Jarak Pandang Eksisting Lapangan [meter]", min_value=0.0, value=float(round(jpm_total + 20.0, 0)), step=10.0)
    selisih_jpm = jarak_lapangan - jpm_total
    rasio_jpm = (jarak_lapangan / jpm_total) * 100.0 if jpm_total > 0 else 0.0
    status_marka = "Marka Putus-putus" if jarak_lapangan >= jpm_total else "Marka Utuh (No Passing)"

    if jarak_lapangan >= jpm_total:
        st.markdown(
            f"""
            <div class="eval-pass">
                <div class="eval-title">Zona Diperbolehkan Mendahului — Memenuhi Syarat ({rasio_jpm:.1f}%)</div>
                <ul style="margin:0; padding-left:1.2rem;">
                    <li><b>Jarak Pandang Lapangan:</b> {jarak_lapangan:.2f} m</li>
                    <li><b>JPM Minimum Teoritis:</b> {jpm_total:.2f} m (Desain Bulat: {jpm_pembulatan_atas} m)</li>
                    <li><b>Selisih Kelebihan Jarak:</b> +{selisih_jpm:.2f} m di atas batas minimum</li>
                    <li><b>Ketentuan Marka Jalan:</b> {status_marka} (diizinkan mendahului).</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div class="eval-fail">
                <div class="eval-title">Zona Dilarang Mendahului / No Passing Zone ({rasio_jpm:.1f}%)</div>
                <ul style="margin:0; padding-left:1.2rem;">
                    <li><b>Jarak Pandang Lapangan:</b> {jarak_lapangan:.2f} m</li>
                    <li><b>JPM Minimum Teoritis:</b> {jpm_total:.2f} m (Desain Bulat: {jpm_pembulatan_atas} m)</li>
                    <li><b>Selisih Kekurangan Jarak:</b> {selisih_jpm:.2f} m dari kebutuhan minimum</li>
                    <li><b>Ketentuan Marka Jalan:</b> {status_marka} disertai rambu larangan mendahului.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Simpan Hasil JPM ke Tabel Rekapitulasi", type="primary"):
        st.session_state.riwayat_jpm.append({
            "V (km/jam)": v,
            "Beda Kecepatan m (km/jam)": m,
            "t1 (s)": round(t1, 2),
            "t2 (s)": round(t2, 2),
            "a (km/jam/s)": round(a, 2),
            "d1 (m)": round(d1, 2),
            "d2 (m)": round(d2, 2),
            "d3 (m)": round(d3, 2),
            "d4 (m)": round(d4, 2),
            "JPM Teoritis (m)": round(jpm_total, 2),
            "Pembulatan Desain (m)": jpm_pembulatan_atas,
            "Pembulatan 5m (m)": jpm_pembulatan_5m,
            "Jarak Lapangan (m)": jarak_lapangan,
            "Selisih (m)": round(selisih_jpm, 2),
            "Rekomendasi Marka": status_marka,
        })
        st.toast("Data JPM ditambahkan ke tabel rekapitulasi.")

    st.markdown("---")

    st.subheader("6. Tabel Rekapitulasi & Ekspor Data JPM")
    if len(st.session_state.riwayat_jpm) > 0:
        df_jpm_rekap = pd.DataFrame(st.session_state.riwayat_jpm)
        st.dataframe(df_jpm_rekap, use_container_width=True)

        buffer_jpm = io.BytesIO()
        with pd.ExcelWriter(buffer_jpm, engine="openpyxl") as writer:
            df_jpm_rekap.to_excel(writer, index=False, sheet_name="Rekap JPM")

        col_btn3, col_btn4 = st.columns([1.4, 4])
        with col_btn3:
            st.download_button(
                "Unduh Rekap Excel (.xlsx)",
                data=buffer_jpm.getvalue(),
                file_name="Rekap_JPM.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
        with col_btn4:
            if st.button("Kosongkan Tabel JPM"):
                st.session_state.riwayat_jpm = []
                st.rerun()
    else:
        st.caption("Belum ada data tersimpan. Tekan tombol 'Simpan Hasil JPM ke Tabel Rekapitulasi' untuk menambahkan baris data.")


# =========================================================
# 7. ROUTING HALAMAN UTAMA
# =========================================================
if st.session_state.halaman == "jph":
    modul_jph()
elif st.session_state.halaman == "jpm":
    modul_jpm()
else:
    halaman_beranda()
