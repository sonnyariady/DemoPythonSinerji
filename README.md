# 💳 Aplikasi Pencatatan Keuangan Pribadi (Streamlit)

> 💡 **Hasil Demo Training Python**: Projek ini merupakan hasil demo dari kegiatan training Python terbaru yang membuktikan bahwa **cukup menggunakan 1 bahasa pemograman (Python)** untuk membangun aplikasi web utuh dari **backend hingga frontend** secara cepat dan efisien.

---

## ✨ Fitur Utama

1. **📊 Ringkasan Keuangan (Metrics Header)**:
   - Total Pemasukan 📈
   - Total Pengeluaran 📉
   - Saldo Saat Ini 💰 (dilengkapi status `Aman` / `Defisit`)

2. **📝 Input Transaksi**:
   - Form input tanggal, jenis transaksi (Pemasukan/Pengeluaran), nominal (Rp), dan keterangan opsional.

3. **📋 Riwayat Transaksi**:
   - Tabel riwayat transaksi bersih dengan format Rupiah dan indikator warna (`🟢 Pemasukan` / `🔴 Pengeluaran`).

4. **📊 Grafik Analisis**:
   - Visualisasi pergerakan arus kas harian menggunakan grafik garis interaktif (`st.line_chart`).

---

## 🚀 Cara Menjalankan Aplikasi

### 1. Prasyarat
Pastikan Anda sudah menginstall **Python** (versi 3.8+).

### 2. Install Dependensi
Buka terminal / PowerShell pada direktori projek dan jalankan:
```bash
pip install -r requirements.txt
```

### 3. Jalankan Aplikasi
Jalankan perintah berikut di terminal:
```bash
python -m streamlit run app.py
```
Aplikasi akan otomatis terbuka di browser pada alamat `http://localhost:8501`.

---

## 🛠️ Teknologi yang Digunakan
- **Python 3** (Backend & Frontend)
- **Streamlit** (Web UI Framework)
- **Pandas** (Pengolahan Data)
- **SQLite3** (Database Lokal)
