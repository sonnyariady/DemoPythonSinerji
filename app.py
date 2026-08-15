import sqlite3 as sql
import pandas as pd
import streamlit as st
from datetime import date

# ----------------------------------------------------
# Database Configuration & Operations
# ----------------------------------------------------
def get_connection():
    return sql.connect('keuangan.db', check_same_thread=False)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transaksi (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tanggal TEXT NOT NULL,
            jenis TEXT NOT NULL,
            jumlah INTEGER NOT NULL,
            keterangan TEXT
        )
    ''')
    conn.commit()
    conn.close()

def tambah_transaksi(tanggal, jenis, jumlah, keterangan):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO transaksi (tanggal, jenis, jumlah, keterangan)
        VALUES (?, ?, ?, ?)
    ''', (tanggal, jenis, jumlah, keterangan))
    conn.commit()
    conn.close()

def ambil_transaksi():
    conn = get_connection()
    data = conn.execute('SELECT tanggal, jenis, jumlah, keterangan FROM transaksi ORDER BY id DESC').fetchall()
    conn.close()
    return data

def ringkasan_transaksi(data):
    pemasukan = sum(item[2] for item in data if item[1] == 'Pemasukan')
    pengeluaran = sum(item[2] for item in data if item[1] == 'Pengeluaran')
    saldo = pemasukan - pengeluaran
    return pemasukan, pengeluaran, saldo

# Initialize Database
init_db()

# ----------------------------------------------------
# Page Layout & Config
# ----------------------------------------------------
st.set_page_config(page_title="Aplikasi Keuangan", page_icon="💳", layout="centered")
st.title("💳 Pencatatan Keuangan Pribadi")
st.markdown("Catat dan pantau arus kas Anda dengan mudah.")
st.divider()

# Ringkasan Transaksi
data = ambil_transaksi()
pemasukan, pengeluaran, saldo = ringkasan_transaksi(data)

col1, col2, col3 = st.columns(3)
col1.metric(label="Total Pemasukan 📈", value=f"Rp {pemasukan:,}")
col2.metric(label="Total Pengeluaran 📉", value=f"Rp {pengeluaran:,}")
col3.metric(
    label="Saldo Saat Ini 💰",
    value=f"Rp {saldo:,}",
    delta="Aman" if saldo >= 0 else "Defisit",
    delta_color="normal" if saldo >= 0 else "inverse"
)

st.divider()

# Navigation Tabs
tab1, tab2, tab3 = st.tabs(["📝 Input Transaksi", "📋 Riwayat Transaksi", "📊 Grafik Analisis"])

# ====================================================
# TAB 1: INPUT TRANSAKSI
# ====================================================
with tab1:
    st.header("Input Transaksi Baru")
    
    with st.form("form_transaksi", clear_on_submit=True):
        tanggal = st.date_input("Tanggal Transaksi", value=date.today())
        
        c1, c2 = st.columns(2)
        with c1:
            jenis = st.selectbox("Jenis Transaksi", ["Pemasukan", "Pengeluaran"])
        with c2:
            jumlah = st.number_input("Jumlah (Rp)", min_value=0, step=1000, value=0)
            
        keterangan = st.text_area(
            "Keterangan (Opsional)", 
            placeholder="Contoh: Gaji bulanan, Beli makan, dll"
        )
        
        submitted = st.form_submit_button("Simpan Transaksi")
        
        if submitted:
            if jumlah <= 0:
                st.warning("Jumlah transaksi harus lebih dari 0!")
            else:
                tambah_transaksi(tanggal.strftime("%Y-%m-%d"), jenis, jumlah, keterangan)
                st.success("Transaksi berhasil disimpan!")
                st.rerun()

# ====================================================
# TAB 2: RIWAYAT TRANSAKSI
# ====================================================
with tab2:
    st.header("Riwayat Transaksi")
    
    if data:
        df = pd.DataFrame(data, columns=["Tanggal", "Jenis", "Jumlah (Rp)", "Keterangan"])
        
        # Format Tanggal -> DD/MM/YYYY
        df['Tanggal'] = pd.to_datetime(df['Tanggal']).dt.strftime('%d/%m/%Y')
        
        # Format Jenis dengan bulatan indikator warna
        df['Jenis'] = df['Jenis'].apply(lambda x: f"🟢 {x}" if x == "Pemasukan" else f"🔴 {x}")
        
        # Format Jumlah (Rp)
        df['Jumlah (Rp)'] = df['Jumlah (Rp)'].apply(lambda x: f"Rp {x:,}")
        
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("Belum ada transaksi yang dicatat.")

# ====================================================
# TAB 3: GRAFIK ANALISIS
# ====================================================
with tab3:
    st.subheader("Pergerakan Arus Kas")
    if not data:
        st.info("💡 Belum ada data untuk ditampilkan di grafik.")
    else:
        # Convert ke Pandas Dataframe
        df_chart = pd.DataFrame(data, columns=["Tanggal", "Jenis", "Jumlah (Rp)", "Keterangan"])
        
        # Kelompokkan berdasarkan tanggal dan jenis, lalu jumlahkan
        df_grouped = df_chart.groupby(["Tanggal", "Jenis"])["Jumlah (Rp)"].sum().reset_index()
        
        # Pivot agar Pemasukan dan Pengeluaran menjadi kolom terpisah
        df_pivot = df_grouped.pivot(index="Tanggal", columns="Jenis", values="Jumlah (Rp)").fillna(0)
        
        # Buat grafik garis (Line Chart)
        st.line_chart(df_pivot, use_container_width=True)