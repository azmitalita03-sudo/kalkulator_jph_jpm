import io
import math
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

# =========================================================
# 1. KONFIGURASI HALAMAN & CUSTOM CSS
# =========================================================
st.set_page_config(
    page_title="SIPANDANG - Kalkulator JPH & JPM",
    page_icon="🛣️",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #f4f6f9;
    }
    [data-testid="stSidebar"] {
        background-color: #e9eef4;
    }
    .hero-box {
        background: linear-gradient(135deg, #1b4332 0%, #2d6a4f 100%);
        padding: 2.2rem 2.5rem;
        border-radius: 14px;
        color: #ffffff;
        margin-bottom: 1.5rem;
        box-shadow: 0 6px 18px rgba(27, 67, 50, 0.15);
    }
    .hero-badge {
        display: inline-block;
        background-color: rgba(255, 255, 255, 0.18);
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 0.75rem;
    }
    .hero-title {
        font-size: 2.1rem;
        font-weight: 800;
        margin: 0 0 0.5rem 0;
        color: #ffffff !important;
    }
    .hero-subtitle {
        font-size: 1rem;
        color: #e8f5e9;
        margin: 0;
        line-height: 1.55;
    }
    .module-card {
        background-color: #ffffff;
        border: 1px solid #dce3ec;
        border-top: 5px solid #1b4332;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 3px 10px rgba(0, 0, 0, 0.04);
        margin-bottom: 0.75rem;
        min-height: 225px;
    }
    .module-card-jpm {
        border-top-color: #1565c0;
    }
    .module-card h3 {
        margin-top: 0;
        color: #1e293b;
        font-size: 1.25rem;
    }
    .module-card p {
        color: #475569;
        font-size: 0.93rem;
        line-height: 1.5;
    }
    .module-tag {
        display: inline-block;
        background-color: #f1f5f9;
        color: #334155;
        font-size: 0.78rem;
        font-weight: 600;
        padding: 3px 9px;
        border-radius: 6px;
        margin-right: 5px;
        margin-top: 4px;
    }
    .detail-box {
        background-color: #ffffff;
        border: 1px solid #dce3ec;
        border-left: 5px solid #1b4332;
        border-radius: 10px;
        padding: 1.2rem 1.4rem;
        margin-bottom: 1rem;
    }
    .detail-box-blue {
        border-left-color: #1565c0;
    }
    .section-header {
        color: #1b4332;
        font-weight: 700;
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
    col_nav1, col_nav2, col_nav3, col_spacer = st.columns([1.2, 1.4, 1.6, 3.8])
    with col_nav1:
        st.button(
            "🏠 Beranda",
            on_click=pindah_halaman,
            args=("beranda",),
            use_container_width=True,
        )
    with col_nav2:
        st.button(
            "🛑 Hitung JPH",
            type="primary" if aktif == "jph" else "secondary",
            on_click=pindah_halaman,
            args=("jph",),
            use_container_width=True,
        )
    with col_nav3:
        st.button(
            "🚗 Hitung JPM",
            type="primary" if aktif == "jpm" else "secondary",
            on_click=pindah_halaman,
            args=("jpm",),
            use_container_width=True,
        )
    st.markdown("---")


# =========================================================
# 3. FUNGSI ANIMASI HTML5 SVG (MULUS / TANPA LAG)
# =========================================================
def render_jph_smooth_anim(jht, jhf, jph_total, jph_lapangan):
    max_dist = max(jph_total * 1.18, jph_lapangan * 1.15, 50.0)
    width = 920
    height = 230
    margin_x = 60

    def to_x(meter):
        return margin_x + (meter / max_dist) * (width - 2 * margin_x)

    x_start = to_x(0)
    x_jht = to_x(jht)
    x_stop = to_x(jph_total)
    x_lap = to_x(jph_lapangan)
    jarak_gerak_px = x_stop - x_start

    html_code = f"""
    <div style="background:#ffffff; border-radius:12px; padding:14px; border:1px solid #dce3ec; font-family:sans-serif;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
            <span style="font-size:13px; color:#1e293b; font-weight:700;">Simulasi Pengereman Kendaraan (Real-Time)</span>
            <button onclick="playJPH()" style="background:#1b4332; color:white; border:none; padding:6px 14px; border-radius:6px; cursor:pointer; font-size:12px; font-weight:600;">
                ▶ Putar / Ulangi Animasi
            </button>
        </div>
        <svg viewBox="0 0 {width} {height}" style="width:100%; height:auto; display:block; background:#f8fafc; border-radius:8px; border:1px solid #e2e8f0;">
            <rect x="25" y="88" width="{width - 50}" height="54" rx="6" fill="#e2e8f0"/>
            <line x1="30" y1="115" x2="{width - 30}" y2="115" stroke="#64748b" stroke-width="2" stroke-dasharray="8,6"/>

            <line x1="{x_start}" y1="162" x2="{x_jht}" y2="162" stroke="#2E7D32" stroke-width="3"/>
            <text x="{(x_start + x_jht)/2}" y="180" text-anchor="middle" fill="#2E7D32" font-size="11" font-weight="bold">Jht (Tanggap): {jht:.1f} m</text>

            <line x1="{x_jht}" y1="162" x2="{x_stop}" y2="162" stroke="#E65100" stroke-width="3"/>
            <text x="{(x_jht + x_stop)/2}" y="180" text-anchor="middle" fill="#E65100" font-size="11" font-weight="bold">Jhf (Rem): {jhf:.1f} m</text>

            <line x1="{x_lap}" y1="26" x2="{x_lap}" y2="202" stroke="#dc2626" stroke-width="2" stroke-dasharray="5,4"/>
            <text x="{min(x_lap + 6, width - 135)}" y="40" fill="#dc2626" font-size="11" font-weight="bold">Lapangan: {jph_lapangan:.0f} m</text>

            <g transform="translate({x_stop}, 115)">
                <circle cx="0" cy="0" r="11" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
                <line x1="-5" y1="-5" x2="5" y2="5" stroke="#dc2626" stroke-width="2.5"/>
                <line x1="5" y1="-5" x2="-5" y2="5" stroke="#dc2626" stroke-width="2.5"/>
                <text x="0" y="-18" text-anchor="middle" fill="#dc2626" font-size="11" font-weight="bold">Titik Henti ({jph_total:.1f} m)</text>
            </g>

            <g id="carJPH" transform="translate({x_start}, 115)">
                <rect x="-25" y="-11" width="50" height="22" rx="5" fill="#1565C0"/>
                <rect x="19" y="-7" width="4" height="5" fill="#fde047"/>
                <rect x="19" y="2" width="4" height="5" fill="#fde047"/>
                <text x="-2" y="3" text-anchor="middle" fill="white" font-size="9" font-weight="bold">MOBIL</text>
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
                car.setAttribute("transform", `translate(${{curX}}, 115)`);
                if (t < 1) {{
                    animIdJPH = requestAnimationFrame(step);
                }}
            }}
            animIdJPH = requestAnimationFrame(step);
        }}
        playJPH();
    </script>
    """
    components.html(html_code, height=295)


def render_jpm_smooth_anim(d1, d2, d3, d4, jpm_total):
    total_span = max(jpm_total * 1.08, 100.0)
    width = 920
    height = 275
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
    <div style="background:#ffffff; border-radius:12px; padding:14px; border:1px solid #dce3ec; font-family:sans-serif;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
            <span style="font-size:13px; color:#1e293b; font-weight:700;">Simulasi Manuver Mendahului 2-Lajur 2-Arah (Real-Time)</span>
            <button onclick="playJPM()" style="background:#1565c0; color:white; border:none; padding:6px 14px; border-radius:6px; cursor:pointer; font-size:12px; font-weight:600;">
                ▶ Putar / Ulangi Animasi
            </button>
        </div>
        <svg viewBox="0 0 {width} {height}" style="width:100%; height:auto; display:block; background:#f8fafc; border-radius:8px; border:1px solid #e2e8f0;">
            <rect x="25" y="75" width="{width - 50}" height="100" rx="6" fill="#e2e8f0"/>
            <line x1="25" y1="75" x2="{width - 25}" y2="75" stroke="#475569" stroke-width="2"/>
            <line x1="25" y1="125" x2="{width - 25}" y2="125" stroke="#1e293b" stroke-width="2" stroke-dasharray="10,8"/>
            <line x1="25" y1="175" x2="{width - 25}" y2="175" stroke="#475569" stroke-width="2"/>

            <line x1="{x_d123}" y1="48" x2="{x_end}" y2="48" stroke="#C62828" stroke-width="3"/>
            <text x="{(x_d123 + x_end)/2}" y="38" text-anchor="middle" fill="#C62828" font-size="11" font-weight="bold">d4 (Lawan): {d4:.1f} m</text>

            <line x1="{x0}" y1="202" x2="{x_d1}" y2="202" stroke="#1565C0" stroke-width="3"/>
            <text x="{(x0 + x_d1)/2}" y="220" text-anchor="middle" fill="#1565C0" font-size="11" font-weight="bold">d1: {d1:.1f}m</text>

            <line x1="{x_d1}" y1="202" x2="{x_d12}" y2="202" stroke="#2E7D32" stroke-width="3"/>
            <text x="{(x_d1 + x_d12)/2}" y="220" text-anchor="middle" fill="#2E7D32" font-size="11" font-weight="bold">d2: {d2:.1f}m</text>

            <line x1="{x_d12}" y1="202" x2="{x_d123}" y2="202" stroke="#E65100" stroke-width="3"/>
            <text x="{(x_d12 + x_d123)/2}" y="220" text-anchor="middle" fill="#E65100" font-size="11" font-weight="bold">d3: {d3:.1f}m</text>

            <g id="carB" transform="translate({xb_start}, 150)">
                <rect x="-25" y="-10" width="50" height="20" rx="5" fill="#64748b"/>
                <rect x="19" y="-6" width="4" height="4" fill="#fde047"/>
                <rect x="19" y="2" width="4" height="4" fill="#fde047"/>
                <text x="-2" y="3" text-anchor="middle" fill="white" font-size="8.5" font-weight="bold">B (Lambat)</text>
            </g>

            <g id="carC" transform="translate({x_end}, 100)">
                <rect x="-25" y="-10" width="50" height="20" rx="5" fill="#C62828"/>
                <rect x="-23" y="-6" width="4" height="4" fill="#fde047"/>
                <rect x="-23" y="2" width="4" height="4" fill="#fde047"/>
                <text x="2" y="3" text-anchor="middle" fill="white" font-size="8.5" font-weight="bold">C (Lawan)</text>
            </g>

            <g id="carA" transform="translate({x0}, 150)">
                <rect x="-25" y="-10" width="50" height="20" rx="5" fill="#1565C0"/>
                <rect x="19" y="-6" width="4" height="4" fill="#fde047"/>
                <rect x="19" y="2" width="4" height="4" fill="#fde047"/>
                <text x="-2" y="3" text-anchor="middle" fill="white" font-size="8.5" font-weight="bold">A (Anda)</text>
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
                let curYA = 150;
                if (curXA < turnOutEnd && turnOutEnd > xA0) {{
                    const r = (curXA - xA0) / (turnOutEnd - xA0);
                    curYA = 150 - r * 50;
                }} else if (curXA > mergeStart && xAEnd > mergeStart) {{
                    const r = (curXA - mergeStart) / (xAEnd - mergeStart);
                    curYA = 100 + r * 50;
                }} else {{
                    curYA = 100;
                }}

                const curXB = xB0 + p * (xBEnd - xB0);
                const curXC = xC0 - p * (xC0 - xCEnd);

                carA.setAttribute("transform", `translate(${{curXA}}, ${{curYA}})`);
                carB.setAttribute("transform", `translate(${{curXB}}, 150)`);
                carC.setAttribute("transform", `translate(${{curXC}}, 100)`);

                if (p < 1) {{
                    animIdJPM = requestAnimationFrame(step);
                }}
            }}
            animIdJPM = requestAnimationFrame(step);
        }}
        playJPM();
    </script>
    """
    components.html(html_code, height=340)


# =========================================================
# 4. HALAMAN BERANDA (WELCOME SCREEN)
# =========================================================
def halaman_beranda():
    st.markdown(
        """
        <div class="hero-box">
            <div class="hero-badge">PEDOMAN DESAIN GEOMETRIK JALAN — BINA MARGA 2021</div>
            <h1 class="hero-title">Selamat Datang di SIPANDANG</h1>
            <p class="hero-subtitle">
                Aplikasi Perhitungan dan Simulasi <b>Jarak Pandang Henti (JPH)</b> serta <b>Jarak Pandang Mendahului (JPM)</b>
                untuk perencanaan geometrik jalan raya. Silakan pilih modul perhitungan yang ingin Anda gunakan di bawah ini.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_jph, col_jpm = st.columns(2, gap="large")

    with col_jph:
        st.markdown(
            """
            <div class="module-card">
                <h3>🛑 1. Jarak Pandang Henti (JPH)</h3>
                <p>
                    Menghitung panjang jalan minimum yang diperlukan pengemudi untuk menghentikan kendaraannya
                    dengan aman setelah melihat rintangan di lajur lalu lintas, dengan memperhitungkan pengaruh
                    kecepatan rencana dan kelandaian jalan.
                </p>
                <div>
                    <span class="module-tag">Kecepatan Rencana (VR)</span>
                    <span class="module-tag">Kelandaian (G%)</span>
                    <span class="module-tag">Jht & Jhf</span>
                    <span class="module-tag">Rincian Rumus & Evaluasi</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button(
            "🛑 Mulai Hitung JPH",
            type="primary",
            on_click=pindah_halaman,
            args=("jph",),
            use_container_width=True,
        )

    with col_jpm:
        st.markdown(
            """
            <div class="module-card module-card-jpm">
                <h3>🚗 2. Jarak Pandang Mendahului (JPM)</h3>
                <p>
                    Menghitung jarak pandang minimum yang dibutuhkan kendaraan untuk mendahului kendaraan lain
                    yang bergerak lebih lambat pada jalan 2-lajur 2-arah tanpa terganggu kendaraan dari arah
                    berlawanan, lengkap dengan rincian parameter regresi dan rekomendasi marka jalan.
                </p>
                <div>
                    <span class="module-tag">Parameter Regresi (t1, t2, a, d3)</span>
                    <span class="module-tag">Komponen d1 – d4</span>
                    <span class="module-tag">Rekomendasi Marka</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button(
            "🚗 Mulai Hitung JPM",
            type="primary",
            on_click=pindah_halaman,
            args=("jpm",),
            use_container_width=True,
        )

    st.markdown("---")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.info("📐 **Acuan Teknis Terstandar**\n\nSeluruh parameter mengacu pada Pedoman Desain Geometrik Jalan (PDGJ) Bina Marga 2021.")
    with c2:
        st.info("📑 **Lembar Hasil Terperinci**\n\nDilengkapi rincian substitusi rumus, nilai parameter regresi, pembulatan desain, dan selisih evaluasi.")
    with c3:
        st.info("📥 **Rekap & Ekspor Excel**\n\nSimpan beberapa skenario perhitungan sekaligus dan unduh hasilnya ke format `.xlsx`.")


# =========================================================
# 5. MODUL 1: JARAK PANDANG HENTI (JPH)
# =========================================================
def modul_jph():
    tampilkan_navigasi_atas("jph")

    st.markdown('<h1 class="section-header">🛑 Kalkulator Jarak Pandang Henti (JPH)</h1>', unsafe_allow_html=True)
    st.caption("Perhitungan dan Analisis Teknis JPH Berdasarkan **Pedoman Desain Geometrik Jalan (Bina Marga 2021)**")

    # Sidebar Parameter JPH
    st.sidebar.header("📋 Parameter Perencanaan (JPH)")
    vr = st.sidebar.number_input("Kecepatan Rencana / Desain (VR) [km/jam]", min_value=20, max_value=120, value=80, step=5)
    g_percent = st.sidebar.number_input("Kelandaian Jalan (G) [%]", min_value=-15.0, max_value=15.0, value=-0.63, step=0.1, format="%.2f")
    jph_lapangan = st.sidebar.number_input("Jarak Pandang Eksisting Lapangan (m)", min_value=0.0, value=150.0, step=5.0)

    with st.sidebar.expander("⚙️ Parameter Standar Bina Marga 2021"):
        t_reaksi = st.number_input("Waktu Tanggap / Reaksi (t) [detik]", min_value=1.0, max_value=5.0, value=2.5, step=0.1)
        a_decel = st.number_input("Tingkat Perlambatan (a) [m/detik²]", min_value=1.0, max_value=10.0, value=3.4, step=0.1)
        g_grav = 9.81

    # Perhitungan JPH
    g_decimal = g_percent / 100.0
    v_ms = 0.278 * vr
    jht = v_ms * t_reaksi
    f_eq = a_decel / g_grav
    denom = f_eq + g_decimal

    if denom <= 0:
        st.error("⚠️ **Peringatan Bahaya:** Kombinasi kelandaian turunan terlalu curam melebihi batas koefisien gesek! Kendaraan tidak dapat berhenti.")
        st.stop()

    jhf = (vr**2) / (254 * denom)
    jph_total = jht + jhf
    jph_pembulatan_atas = math.ceil(jph_total)
    jph_pembulatan_5m = math.ceil(jph_total / 5.0) * 5

    selisih_jph = jph_lapangan - jph_total
    rasio_kecukupan = (jph_lapangan / jph_total) * 100.0 if jph_total > 0 else 0.0
    status_aman = "AMAN" if jph_lapangan >= jph_total else "TIDAK AMAN"

    # Estimasi kecepatan aman maksimum (V_maks) pada kondisi jarak lapangan eksisting
    coef_a = 1.0 / (254.0 * denom)
    coef_b = 0.278 * t_reaksi
    v_maks_aman = (-coef_b + math.sqrt(coef_b**2 + 4.0 * coef_a * jph_lapangan)) / (2.0 * coef_a)

    # Metrik Ringkasan Utama
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(
            label="1. Jarak Tanggap (Jht)",
            value=f"{jht:.2f} m",
            delta=f"{(jht / jph_total) * 100:.1f}% dari total JPH",
            delta_color="off",
        )
    with col2:
        st.metric(
            label="2. Jarak Pengereman (Jhf)",
            value=f"{jhf:.2f} m",
            delta=f"{(jhf / jph_total) * 100:.1f}% dari total JPH",
            delta_color="off",
        )
    with col3:
        st.metric(
            label="3. Total JPH Teoritis",
            value=f"{jph_total:.2f} m",
            delta=f"Desain: {jph_pembulatan_atas} m (5m: {jph_pembulatan_5m} m)",
        )
    with col4:
        st.metric(
            label="4. Selisih Terhadap Lapangan",
            value=f"{selisih_jph:+.2f} m",
            delta=f"Kecukupan: {rasio_kecukupan:.1f}% ({status_aman})",
            delta_color="normal" if status_aman == "AMAN" else "inverse",
        )

    if st.button("💾 Simpan Hasil JPH ke Tabel", type="primary"):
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
        st.success("✅ Data berhasil ditambahkan ke tabel rekapitulasi!")

    st.markdown("---")

    # Lembar Rincian Perhitungan Bertahap JPH
    st.subheader("📐 Lembar Rincian Parameter & Langkah Perhitungan JPH")
    col_det1, col_det2 = st.columns([1.15, 1], gap="large")

    with col_det1:
        st.markdown("**1. Substitusi Rumus Perhitungan:**")
        st.latex(rf"f = \frac{{a}}{{g}} = \frac{{{a_decel:.2f}}}{{{g_grav:.2f}}} = {f_eq:.4f} \quad ; \quad G = \frac{{{g_percent:+.2f}\%}}{{100}} = {g_decimal:+.4f}")
        st.latex(rf"J_{{ht}} = 0,278 \cdot V_R \cdot t = 0,278 \times {vr} \times {t_reaksi:.1f} = \mathbf{{{jht:.2f}\text{{ m}}}}")
        st.latex(rf"J_{{hf}} = \frac{{V_R^2}}{{254 \cdot (f + G)}} = \frac{{{vr}^2}}{{254 \times ({f_eq:.4f} {g_decimal:+.4f})}} = \mathbf{{{jhf:.2f}\text{{ m}}}}")
        st.latex(rf"JPH_{{teoritis}} = J_{{ht}} + J_{{hf}} = {jht:.2f} + {jhf:.2f} = \mathbf{{{jph_total:.2f}\text{{ m}}}}")

    with col_det2:
        st.markdown("**2. Ringkasan Parameter & Pembulatan Desain:**")
        df_ringkas_jph = pd.DataFrame({
            "Parameter / Output": [
                "Kecepatan Rencana (VR)",
                "Kecepatan dalam m/detik (0,278 × VR)",
                "Kelandaian Jalan (G)",
                "Faktor Gesek + Kelandaian (f + G)",
                "JPH Teoritis (Hasil Hitung)",
                "JPH Desain (Pembulatan ke Atas)",
                "JPH Desain Praktis (Kelipatan 5 m)",
                "Kecepatan Maks. Aman di Lapangan",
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
        st.dataframe(df_ringkas_jph.set_index("Parameter / Output"), use_container_width=True)

    st.markdown("---")

    # Evaluasi & Grafik Komposisi Statis JPH
    col_eval1, col_eval2 = st.columns([1, 1], gap="large")
    with col_eval1:
        st.subheader("🛡️ Evaluasi Teknis Keamanan Lokasi")
        if status_aman == "AMAN":
            st.success(
                f"### **STATUS: DESAIN AMAN ({rasio_kecukupan:.1f}%)**\n"
                f"* **Jarak Pandang Lapangan:** {jph_lapangan:.2f} m\n"
                f"* **JPH Minimum Teoritis:** {jph_total:.2f} m (Desain Bulat: {jph_pembulatan_atas} m)\n"
                f"* **Selisih Kelebihan Jarak:** **+{selisih_jph:.2f} m** di atas batas minimum\n"
                f"* **Kapasitas Kecepatan Aman Maksimum:** hingga **{v_maks_aman:.1f} km/jam**\n\n"
                f"Ruang bebas pandang eksisting mencukupi kebutuhan jarak henti pada kecepatan rencana **{vr} km/jam**."
            )
        else:
            st.error(
                f"### **STATUS: TIDAK AMAN ({rasio_kecukupan:.1f}%)**\n"
                f"* **Jarak Pandang Lapangan:** {jph_lapangan:.2f} m\n"
                f"* **JPH Minimum Teoritis:** {jph_total:.2f} m (Desain Bulat: {jph_pembulatan_atas} m)\n"
                f"* **Selisih Kekurangan Jarak:** **{selisih_jph:.2f} m** dari kebutuhan minimum\n"
                f"* **Batas Kecepatan Aman Eksisting:** maksimal **{v_maks_aman:.1f} km/jam**\n\n"
                f"**Rekomendasi Teknis:** Tambahkan ruang bebas pandang minimal **{abs(selisih_jph):.2f} m** atau pasang rambu batas kecepatan maksimal **{math.floor(v_maks_aman / 5) * 5} km/jam**."
            )

    with col_eval2:
        st.subheader("📊 Grafik Komposisi JPH")
        fig_bar, ax_bar = plt.subplots(figsize=(6, 2.9))
        ax_bar.barh(["JPH Desain"], [jht], color="#2E7D32", label=f"Jht: {jht:.1f} m")
        ax_bar.barh(["JPH Desain"], [jhf], left=[jht], color="#E65100", label=f"Jhf: {jhf:.1f} m")
        ax_bar.set_xlabel("Jarak (meter)")
        ax_bar.set_xlim(0, max(jph_total * 1.25, jph_lapangan * 1.15))
        ax_bar.axvline(x=jph_lapangan, color="red", linestyle="--", linewidth=2, label=f"Lapangan: {jph_lapangan:.0f} m")
        ax_bar.legend(loc="upper right", fontsize=8)
        plt.tight_layout()
        st.pyplot(fig_bar, use_container_width=True)
        plt.close(fig_bar)

    st.markdown("---")

    # Visualisasi Animasi JPH (HTML5 SVG)
    st.subheader("🚗 Visualisasi Animasi Pergerakan Kendaraan (JPH)")
    render_jph_smooth_anim(jht, jhf, jph_total, jph_lapangan)

    st.markdown("---")

    # Tabel Rekapitulasi & Export Excel JPH
    st.subheader("📑 Tabel Rekapitulasi Data JPH")
    if len(st.session_state.riwayat_jph) > 0:
        df_jph = pd.DataFrame(st.session_state.riwayat_jph)
        st.dataframe(df_jph, use_container_width=True)
        buffer = io.BytesIO()
        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            df_jph.to_excel(writer, index=False, sheet_name="Rekap JPH")

        col_btn1, col_btn2 = st.columns([1.3, 4])
        with col_btn1:
            st.download_button(
                "📥 Download Excel JPH",
                data=buffer.getvalue(),
                file_name="Rekap_JPH.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
        with col_btn2:
            if st.button("🗑️ Hapus Data JPH"):
                st.session_state.riwayat_jph = []
                st.rerun()
    else:
        st.info("Belum ada data JPH yang disimpan. Klik **Simpan Hasil JPH ke Tabel** untuk merekap.")


# =========================================================
# 6. MODUL 2: JARAK PANDANG MENDAHULUI (JPM)
# =========================================================
def modul_jpm():
    tampilkan_navigasi_atas("jpm")

    st.markdown('<h1 class="section-header">🚗 Kalkulator Jarak Pandang Mendahului (JPM)</h1>', unsafe_allow_html=True)
    st.caption("Perhitungan dan Analisis Teknis JPM Jalan 2-Lajur 2-Arah Berdasarkan **Pedoman Desain Geometrik Jalan (Bina Marga 2021)**")

    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.subheader("1. Input Kecepatan Kendaraan")
        v = st.number_input("Kecepatan Kendaraan yang Mendahului (v) [km/jam]", min_value=30.0, max_value=120.0, value=80.0, step=5.0)
        m = st.number_input("Beda Kecepatan dengan Kendaraan Lambat (m) [km/jam]", min_value=10.0, max_value=25.0, value=15.0, step=1.0)
        v_lambat = v - m

        t1_auto = 2.12 + (0.026 * v)
        t2_auto = 6.56 + (0.052 * v)
        a_auto = 2.05 + (0.0035 * v)
        d3_auto = 10.0 + (0.6 * v)

        st.info(f"Kecepatan kendaraan yang didahului (lambat) = **{v_lambat:.1f} km/jam**. Parameter empiris dihitung otomatis via regresi linier.")

        with st.expander("⚙️ Penyesuaian Parameter Empiris (Manual)"):
            t1 = st.number_input("Waktu Manuver Awal t1 (detik)", value=round(t1_auto, 2), step=0.1)
            t2 = st.number_input("Waktu di Lajur Lawan t2 (detik)", value=round(t2_auto, 2), step=0.1)
            a = st.number_input("Percepatan a (km/jam/detik)", value=round(a_auto, 2), step=0.05)
            d3 = st.number_input("Jarak Bebas Aman d3 (meter)", value=round(d3_auto, 2), step=5.0)

    with col2:
        st.subheader("📐 Rumus Regresi Empiris (Bina Marga 2021)")
        st.markdown("Nilai parameter waktu, percepatan, dan jarak bebas terhadap Kecepatan ($V$):")
        st.latex(r"t_1 = 2.12 + 0.026 \cdot V")
        st.latex(r"t_2 = 6.56 + 0.052 \cdot V")
        st.latex(r"a = 2.05 + 0.0035 \cdot V")
        st.latex(r"d_3 = 10 + 0.6 \cdot V")

    st.markdown("---")

    # Perhitungan Komponen JPM
    d1 = 0.278 * t1 * (v - m + (a * t1 / 2.0))
    d2 = 0.278 * v * t2
    d4 = (2.0 / 3.0) * d2
    jpm_total = d1 + d2 + d3 + d4
    jpm_pembulatan_atas = math.ceil(jpm_total)
    jpm_pembulatan_5m = math.ceil(jpm_total / 5.0) * 5

    # Metrik Ringkasan Utama JPM
    st.subheader("📊 Ringkasan Hasil Perhitungan Komponen JPM")
    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("d1 (Manuver Awal)", f"{d1:.2f} m", delta=f"{(d1 / jpm_total) * 100:.1f}%", delta_color="off")
    m2.metric("d2 (Lajur Lawan)", f"{d2:.2f} m", delta=f"{(d2 / jpm_total) * 100:.1f}%", delta_color="off")
    m3.metric("d3 (Jarak Bebas)", f"{d3:.2f} m", delta=f"{(d3 / jpm_total) * 100:.1f}%", delta_color="off")
    m4.metric("d4 (Mobil Lawan)", f"{d4:.2f} m", delta=f"{(d4 / jpm_total) * 100:.1f}%", delta_color="off")
    m5.metric("Total JPM Teoritis", f"{jpm_total:.2f} m", delta=f"Desain: {jpm_pembulatan_atas} m (5m: {jpm_pembulatan_5m} m)")

    # Detail Parameter Regresi & Substitusi Rumus JPM
    st.markdown("---")
    st.subheader("📑 Rincian Parameter Empiris & Langkah Perhitungan JPM")
    col_rincian1, col_rincian2 = st.columns([1.05, 1.15], gap="large")

    with col_rincian1:
        st.markdown("**1. Rincian Parameter Empiris Terhitung:**")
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
            "Nilai Digunakan": [
                f"{t1:.2f} detik",
                f"{t2:.2f} detik",
                f"{a:.2f} km/jam/dtk",
                f"{d3:.2f} m",
            ],
        })
        st.dataframe(df_param_empiris.set_index("Parameter"), use_container_width=True)

        st.markdown("**2. Ringkasan Pembulatan Desain JPM:**")
        df_bulat_jpm = pd.DataFrame({
            "Kategori Hasil": [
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
        st.dataframe(df_bulat_jpm.set_index("Kategori Hasil"), use_container_width=True)

    with col_rincian2:
        st.markdown("**3. Substitusi Rumus Tiap Komponen Jarak:**")
        st.latex(rf"d_1 = 0,278 \cdot t_1 \cdot \left(v - m + \frac{{a \cdot t_1}}{{2}}\right) = 0,278 \times {t1:.2f} \times \left({v:.0f} - {m:.0f} + \frac{{{a:.2f} \times {t1:.2f}}}{{2}}\right) = \mathbf{{{d1:.2f}\text{{ m}}}}")
        st.latex(rf"d_2 = 0,278 \cdot v \cdot t_2 = 0,278 \times {v:.0f} \times {t2:.2f} = \mathbf{{{d2:.2f}\text{{ m}}}}")
        st.latex(rf"d_3 = \mathbf{{{d3:.2f}\text{{ m}}}} \quad \text{{(jarak bebas aman antara kendaraan A dan C)}}")
        st.latex(rf"d_4 = \frac{{2}}{{3}} \cdot d_2 = \frac{{2}}{{3}} \times {d2:.2f} = \mathbf{{{d4:.2f}\text{{ m}}}}")
        st.latex(rf"JPM_{{teoritis}} = {d1:.2f} + {d2:.2f} + {d3:.2f} + {d4:.2f} = \mathbf{{{jpm_total:.2f}\text{{ m}}}}")

    # Tabel Rekap Komponen Geometrik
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
        "Nilai (Meter)": [round(d1, 2), round(d2, 2), round(d3, 2), round(d4, 2)],
        "Proporsi (%)": [
            round((d1 / jpm_total) * 100, 1),
            round((d2 / jpm_total) * 100, 1),
            round((d3 / jpm_total) * 100, 1),
            round((d4 / jpm_total) * 100, 1),
        ],
    })
    st.dataframe(df_jpm_komponen.set_index("Komponen Geometrik"), use_container_width=True)

    st.markdown("---")

    # Visualisasi Animasi JPM (HTML5 SVG)
    st.subheader("🚗 Visualisasi Animasi Pergerakan Kendaraan (JPM)")
    render_jpm_smooth_anim(d1, d2, d3, d4, jpm_total)

    st.markdown("---")

    # Evaluasi Lapangan & Marka Jalan
    st.subheader("🛣️ Evaluasi Lapangan & Rekomendasi Marka Jalan")
    jarak_lapangan = st.number_input("Jarak Pandang Eksisting Lapangan [meter]", min_value=0.0, value=float(round(jpm_total + 20.0, 0)), step=10.0)
    selisih_jpm = jarak_lapangan - jpm_total
    rasio_jpm = (jarak_lapangan / jpm_total) * 100.0 if jpm_total > 0 else 0.0
    status_marka = "Marka Putus-putus" if jarak_lapangan >= jpm_total else "Marka Utuh (No Passing)"

    if jarak_lapangan >= jpm_total:
        st.success(
            f"### **ZONA DIPERBOLEHKAN MENDAHULUI ({rasio_jpm:.1f}%)**\n"
            f"* **Jarak Pandang Lapangan:** {jarak_lapangan:.2f} m\n"
            f"* **JPM Minimum Teoritis:** {jpm_total:.2f} m (Desain Bulat: {jpm_pembulatan_atas} m)\n"
            f"* **Selisih Kelebihan Jarak:** **+{selisih_jpm:.2f} m** di atas batas minimum\n"
            f"* **Rekomendasi Marka Jalan:** **{status_marka}** (pengemudi diizinkan berpindah lajur untuk mendahului)."
        )
    else:
        st.error(
            f"### **ZONA DILARANG MENDAHULUI / NO PASSING ZONE ({rasio_jpm:.1f}%)**\n"
            f"* **Jarak Pandang Lapangan:** {jarak_lapangan:.2f} m\n"
            f"* **JPM Minimum Teoritis:** {jpm_total:.2f} m (Desain Bulat: {jpm_pembulatan_atas} m)\n"
            f"* **Selisih Kekurangan Jarak:** **{selisih_jpm:.2f} m** dari kebutuhan minimum\n"
            f"* **Rekomendasi Marka Jalan:** **{status_marka}** serta pemasangan rambu larangan mendahului."
        )

    if st.button("💾 Simpan Hasil JPM ke Tabel", type="primary"):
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
        st.success("✅ Data berhasil ditambahkan ke tabel rekapitulasi JPM!")

    st.markdown("---")

    # Tabel Rekapitulasi & Export Excel JPM
    st.subheader("📑 Tabel Rekapitulasi Data JPM")
    if len(st.session_state.riwayat_jpm) > 0:
        df_jpm_rekap = pd.DataFrame(st.session_state.riwayat_jpm)
        st.dataframe(df_jpm_rekap, use_container_width=True)

        buffer_jpm = io.BytesIO()
        with pd.ExcelWriter(buffer_jpm, engine="openpyxl") as writer:
            df_jpm_rekap.to_excel(writer, index=False, sheet_name="Rekap JPM")

        col_btn3, col_btn4 = st.columns([1.3, 4])
        with col_btn3:
            st.download_button(
                "📥 Download Excel JPM",
                data=buffer_jpm.getvalue(),
                file_name="Rekap_JPM.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
        with col_btn4:
            if st.button("🗑️ Hapus Data JPM"):
                st.session_state.riwayat_jpm = []
                st.rerun()
    else:
        st.info("Belum ada data JPM yang disimpan. Klik **Simpan Hasil JPM ke Tabel** untuk merekap.")


# =========================================================
# 7. ROUTING HALAMAN UTAMA
# =========================================================
if st.session_state.halaman == "beranda":
    halaman_beranda()
elif st.session_state.halaman == "jph":
    modul_jph()
elif st.session_state.halaman == "jpm":
    modul_jpm()
