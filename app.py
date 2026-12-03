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
            <!-- Grid Teknik Tipis -->
            <line x1="25" y1="55" x2="{width - 25}" y2="55" stroke="#e2e8f0" stroke-width="1"/>
            <line x1="25" y1="185" x2="{width - 25}" y2="185" stroke="#e2e8f0" stroke-width="1"/>

            <!-- Perkerasan Jalan -->
            <rect x="25" y="84" width="{width - 50}" height="52" fill="#cbd5e1" stroke="#64748b" stroke-width="1.2"/>
            <line x1="30" y1="110" x2="{width - 30}" y2="110" stroke="#475569" stroke-width="1.5" stroke-dasharray="10,7"/>

            <!-- Garis Dimensi Jht & Jhf -->
            <line x1="{x_start}" y1="150" x2="{x_start}" y2="166" stroke="#1e3a5f" stroke-width="1.5"/>
            <line x1="{x_jht}" y1="150" x2="{x_jht}" y2="166" stroke="#1e3a5f" stroke-width="1.5"/>
            <line x1="{x_stop}" y1="150" x2="{x_stop}" y2="166" stroke="#1e3a5f" stroke-width="1.5"/>

            <line x1="{x_start}" y1="158" x2="{x_jht}" y2="158" stroke="#1e3a5f" stroke-width="2"/>
            <text x="{(x_start + x_jht)/2}" y="176" text-anchor="middle" fill="#1e3a5f" font-size="11" font-weight="600">Jht = {jht:.2f} m</text>

            <line x1="{x_jht}" y1="158" x2="{x_stop}" y2="158" stroke="#b45309" stroke-width="2"/>
            <text x="{(x_jht + x_stop)/2}" y="176" text-anchor="middle" fill="#b45309" font-size="11" font-weight="600">Jhf = {jhf:.2f} m</text>

            <!-- Batas Jarak Pandang Lapangan -->
            <line x1="{x_lap}" y1="22" x2="{x_lap}" y2="202" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="5,4"/>
            <text x="{min(x_lap + 6, width - 155)}" y="36" fill="#b91c1c" font-size="11" font-weight="600">Batas Lapangan: {jph_lapangan:.1f} m</text>

            <!-- Titik Halangan -->
            <g transform="translate({x_stop}, 110)">
                <rect x="-5" y="-12" width="10" height="24" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.8"/>
                <line x1="-5" y1="-12" x2="5" y2="12" stroke="#b91c1c" stroke-width="1.5"/>
                <line x1="5" y1="-12" x2="-5" y2="12" stroke="#b91c1c" stroke-width="1.5"/>
                <text x="0" y="-19" text-anchor="middle" fill="#b91c1c" font-size="11" font-weight="600">Titik Henti ({jph_total:.2f} m)</text>
            </g>

            <!-- Kendaraan Uji -->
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
            <!-- Badan Jalan 2 Lajur -->
            <rect x="25" y="72" width="{width - 50}" height="96" fill="#cbd5e1" stroke="#475569" stroke-width="1.3"/>
            <line x1="25" y1="120" x2="{width - 25}" y2="120" stroke="#1e293b" stroke-width="1.8" stroke-dasharray="11,8"/>

            <!-- Garis Dimensi d4 (Atas) -->
            <line x1="{x_d123}" y1="40" x2="{x_d123}" y2="56" stroke="#b91c1c" stroke-width="1.5"/>
            <line x1="{x_end}" y1="40" x2="{x_end}" y2="56" stroke="#b91c1c" stroke-width="1.5"/>
            <line x1="{x_d123}" y1="48" x2="{x_end}" y2="48" stroke="#b91c1c" stroke-width="2"/>
            <text x="{(x_d123 + x_end)/2}" y="35" text-anchor="middle" fill="#b91c1c" font-size="11" font-weight="600">d4 = {d4:.2f} m</text>

            <!-- Garis Dimensi d1, d2, d3 (Bawah) -->
            <line x1="{x0}" y1="186" x2="{x0}" y2="202" stroke="#1e3a5f" stroke-width="1.5"/>
            <line x1="{x_d1}" y1="186" x2="{x_d1}" y2="202" stroke="#1e3a5f" stroke-width="1.5"/>
            <line x1="{x_d12}" y1="186" x2="{x_d12}" y2="202" stroke="#1e3a5f" stroke-width="1.5"/>
            <line x1="{x_d123}" y1="186" x2="{x_d123}" y2="202" stroke="#1e3a5f" stroke-width="1.5"/>

            <line x1="{x0}" y1="194" x2="{x_d1}" y2="194" stroke="#1e3a5f" stroke-width="2"/>
            <text x="{(x0 + x_d1)/2}" y="214" text-anchor="middle" fill="#1e3a5f" font-size="11" font-weight="600">d1 = {d1:.1f} m</text>

            <line x1="{x_d1}" y1="194" x2="{x_d12}" y2="194" stroke="#15803d" stroke-width="2"/>
            <text x="{(x_d1 + x_d12)/2}" y="214" text-anchor="middle" fill="#15803d" font-size="11" font-weight="600">d2 = {d2:.1f} m</text>

            <line x1="{x_d12}" y1="194" x2="{x_d123}" y2="194" stroke="#b45309" stroke-width="2"/>
            <text x="{(x_d12 + x_d123)/2}" y="214" text-anchor="middle" fill="#b45309" font-size="11" font-weight="600">d3 = {d3:.1f} m</text>

            <!-- Kendaraan B (Kendaraan Lambat - Lajur Bawah) -->
            <g id="carB" transform="translate({xb_start}, 144)">
                <rect x="-24" y="-9" width="48" height="18" rx="2" fill="#475569" stroke="#0f172a" stroke-width="1"/>
                <text x="0" y="3" text-anchor="middle" fill="#ffffff" font-size="8.5" font-weight="600">KEND. B</text>
            </g>

            <!-- Kendaraan C (Arah Berlawanan - Lajur Atas) -->
            <g id="carC" transform="translate({x_end}, 96)">
                <rect x="-24" y="-9" width="48" height="18" rx="2" fill="#b91c1c" stroke="#450a0a" stroke-width="1"/>
                <text x="0" y="3" text-anchor="middle" fill="#ffffff" font-size="8.5" font-weight="600">KEND. C</text>
            </g>

            <!-- Kendaraan A (Mendahului) -->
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

    # Sidebar Parameter JPH
    st
