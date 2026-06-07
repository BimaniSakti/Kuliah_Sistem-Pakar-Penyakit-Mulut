# TOOTH — Sistem Pakar Diagnosis Penyakit Gigi dan Mulut

<div align="center">

**Tracker Of Oral and Teeth Health**

Sistem pakar berbasis web untuk mendiagnosis penyakit gigi dan mulut  
menggunakan metode **Certainty Factor (CF)**.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=flat&logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.x-4479A1?style=flat&logo=mysql&logoColor=white)
![Status](https://img.shields.io/badge/Status-Development-orange?style=flat)

</div>

---

## 📋 Deskripsi Proyek

TOOTH adalah aplikasi sistem pakar berbasis web yang membantu pengguna mendeteksi dini penyakit gigi dan mulut berdasarkan gejala yang dirasakan. Sistem menggunakan metode **Certainty Factor (CF)** untuk mengukur tingkat keyakinan diagnosis.

### Penyakit yang dapat dideteksi:
| Kode | Nama Penyakit |
|------|--------------|
| P01  | Karies Gigi  |
| P02  | Kalkulus (Karang Gigi) |
| P03  | Gingivitis |
| P04  | Perubahan Warna Gigi |
| P05  | Ulkus Mulut |
| P06  | Gigi Ompong / Tidak Tumbuh |

---

## 🛠️ Tech Stack

| Layer | Teknologi |
|-------|-----------|
| **Backend** | Python 3.10+, Flask 2.x |
| **Database** | MySQL 8.x |
| **Frontend** | HTML5, CSS3 Vanilla, JavaScript |
| **Keamanan** | bcrypt (hash password), Flask Session |

---

## 📁 Struktur Proyek (MVC)

```
TOOTH/
│
├── run.py                      # Entry point — jalankan ini
├── seed_admin.py               # Seeder akun admin pertama
├── requirements.txt            # Dependensi Python
├── db_sistem_pakar.sql         # Schema & data awal database
│
├── app/                        # Package utama (MVC)
│   ├── __init__.py             # App factory (create_app)
│   ├── config.py               # Konfigurasi DB & secret key
│   │
│   ├── models/                 # M — Data Access Layer
│   │   ├── db.py               # Koneksi MySQL
│   │   ├── user_model.py       # CRUD user & autentikasi
│   │   ├── penyakit_model.py   # CRUD penyakit
│   │   ├── gejala_model.py     # CRUD gejala
│   │   ├── aturan_model.py     # CRUD basis aturan CF
│   │   └── riwayat_model.py    # CRUD riwayat konsultasi
│   │
│   ├── controllers/            # C — Route Layer (Flask Blueprints)
│   │   ├── auth_controller.py  # /, /register, /logout
│   │   ├── user_controller.py  # /user, /konsultasi, /hasil, /riwayat
│   │   └── admin_controller.py # /admin/* (semua CRUD)
│   │
│   ├── utils/                  # Utilities
│   │   └── cf_engine.py        # Mesin CF — fungsi murni (no DB)
│   │
│   ├── templates/              # V — View Layer (Jinja2)
│   │   ├── auth/
│   │   │   ├── login.html
│   │   │   └── register.html
│   │   ├── user/
│   │   │   ├── home.html
│   │   │   ├── konsultasi.html
│   │   │   ├── hasil.html
│   │   │   └── riwayat.html
│   │   └── admin/
│   │       ├── dashboard.html
│   │       ├── penyakit.html
│   │       ├── gejala.html
│   │       ├── basis.html
│   │       └── riwayat.html
│   │
│   └── static/                 # Static Files
│       ├── css/
│       │   ├── login.css
│       │   ├── user.css
│       │   └── admin.css
│       └── asset/
│           ├── gigi.png
│           ├── Video.mp4
│           └── *.jpg  (gambar penyakit)
│
├── knowledge_base.md           # Basis pengetahuan (referensi)
├── PRD_SistemPakar_GigiMulut.md
└── .gitignore
```

---

## ⚙️ Instalasi & Menjalankan

### 1. Prasyarat
- Python 3.10 atau lebih baru
- MySQL Server 8.x
- `pip` (package manager Python)

### 2. Clone / Siapkan Proyek
```bash
git clone <repo-url>
cd tooth-sistem-pakar
```

### 3. Buat Virtual Environment & Install Dependensi
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate

pip install -r requirements.txt
```

### 4. Setup Database MySQL
```bash
# Buat database dan import schema
mysql -u root < db_sistem_pakar.sql
```

### 5. Konfigurasi (jika perlu)
Edit `app/config.py` jika konfigurasi database berbeda:
```python
MYSQL_HOST     = 'localhost'
MYSQL_USER     = 'root'
MYSQL_PASSWORD = ''           # Sesuaikan
MYSQL_DATABASE = 'db_penyakit_gigi'
```

### 6. Buat Akun Admin
```bash
python seed_admin.py
# Output: admin@tooth.com / admin123
```

### 7. Jalankan Aplikasi
```bash
python run.py
```

Buka browser: **http://localhost:5000**

---

## 🔐 Akun Default

| Role | Email | Password |
|------|-------|----------|
| Admin | `admin@tooth.com` | `admin123` |
| User | Daftar sendiri via `/register` | — |

> ⚠️ Ganti password admin setelah pertama kali login di lingkungan produksi.

---

## 🧮 Metode Certainty Factor (CF)

Sistem menggunakan formula CF berikut:

### Formula 1 — CF per Gejala
```
CF(H,E)_i = CF_Pakar_i × CF_User_i
```

### Formula 2 — Kombinasi CF Iteratif
```
CF_combine = CF_lama + CF_baru × (1 - CF_lama)
```

### Skala CF User
| Nilai | Label |
|-------|-------|
| 0.0   | Tidak / Tidak Ada |
| 0.2   | Tidak Tahu |
| 0.4   | Kurang Yakin |
| 0.6   | Cukup Yakin |
| 0.8   | Yakin |
| 1.0   | Sangat Yakin |

### Interpretasi CF Final
| CF Final | Label |
|----------|-------|
| ≥ 0.80   | Sangat Mungkin |
| ≥ 0.60   | Kemungkinan Besar |
| ≥ 0.40   | Mungkin |
| < 0.40   | Perlu Perhatian |
| < 0.20   | Tidak ditampilkan |

---

## 🌐 Daftar Route API

### Autentikasi
| Method | Route | Keterangan |
|--------|-------|------------|
| GET/POST | `/` | Halaman login |
| GET/POST | `/register` | Pendaftaran user |
| GET | `/logout` | Logout |

### User
| Method | Route | Keterangan |
|--------|-------|------------|
| GET | `/user` | Beranda user |
| GET | `/konsultasi` | Form pemilihan gejala |
| POST | `/diagnosa` | Proses diagnosa CF |
| GET | `/hasil/<id>` | Hasil diagnosa + perhitungan |
| GET | `/riwayat` | Riwayat konsultasi user |

### Admin (`/admin/*`)
| Method | Route | Keterangan |
|--------|-------|------------|
| GET | `/admin/dashboard` | Dashboard statistik |
| GET/POST | `/admin/penyakit` | Manajemen penyakit |
| GET/POST | `/admin/gejala` | Manajemen gejala |
| GET/POST | `/admin/basis` | Basis pengetahuan CF |
| GET | `/admin/riwayat` | Riwayat seluruh pengguna |

---

## 👥 Tim Pengembang

> Proyek ini dikembangkan sebagai tugas mata kuliah **Sistem Pakar**  
> Program Studi — Semester 6

---

## 📝 Lisensi

Proyek ini dibuat untuk keperluan akademik. Tidak untuk distribusi komersial.
