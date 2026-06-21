# ClipHub

ClipHub adalah aplikasi web inovatif berbasis **Laravel 12** dan **Tailwind CSS 4** yang menjembatani kolaborasi antara **Brand** dan **Kreator Konten**. Melalui ClipHub, Brand dapat membuat campaign untuk mempromosikan produk mereka, dan Kreator dapat mengikuti campaign tersebut dengan mengirimkan konten (submission) untuk mendapatkan *reward* sesuai jumlah views.

ClipHub juga dilengkapi dengan fitur canggih **AI Auto-Clipper** bertenaga Groq, yt-dlp, dan FFmpeg, yang memudahkan kreator untuk secara otomatis memotong video panjang dari YouTube menjadi video vertikal (Shorts/Reels/TikTok) dengan momen terbaik dan *subtitle* dinamis.

---

## Daftar Isi

1. [Fitur Utama](#fitur-utama)
2. [Prasyarat Sistem](#prasyarat-sistem)
3. [Panduan Instalasi Lengkap](#panduan-instalasi-lengkap)
4. [Konfigurasi AI Auto-Clipper](#konfigurasi-ai-auto-clipper)
5. [Menjalankan Aplikasi](#menjalankan-aplikasi)
6. [Akun Demo](#akun-demo)
7. [Struktur Database Utama](#struktur-database-utama)
8. [Alur Bisnis & Budget](#alur-bisnis--budget)

---

## Fitur Utama

ClipHub memiliki 3 peran utama (Admin, Brand, Kreator) dengan fitur tersendiri:

### 🌟 Kreator
- **Dashboard Kreator:** Statistik penghasilan, performa views, dan status *submissions*.
- **Marketplace Campaign:** Mencari dan bergabung (join) ke campaign brand yang tersedia.
- **Sistem Submission:** Mengklaim views konten dengan menyertakan URL video (TikTok/IG/YouTube) dan bukti screenshot analytics.
- **Wallet & Withdrawal:** Sistem dompet digital terintegrasi. Kreator dapat memantau riwayat transaksi dan menarik dana (Withdrawal) ke rekening bank.
- **AI Auto-Clipper:** Memotong video panjang dari YouTube menjadi klip pendek secara otomatis dengan bantuan AI (Groq Llama 3), lengkap dengan *smart cropping* (9:16) dan auto-captions.
- **Notifikasi:** Pemberitahuan real-time mengenai status *submission* dan pencairan dana.

### 🏢 Brand
- **Dashboard Brand:** Memantau performa campaign dan pengeluaran (budget spent).
- **Manajemen Campaign:** Membuat dan mengelola campaign, menetapkan budget total, kuota, serta *reward* per 1.000 views.
- **Review Submission (Level 1):** Menganalisis bukti *analytics* kreator dan menentukan persetujuan (Approve/Reject).
- **Sistem Finance & Top Up:** Mengisi saldo brand secara instan dan aman melalui integrasi *payment gateway* (Midtrans).
- **Sistem Escrow:** Dana *reward* otomatis ditahan sementara untuk menjamin keamanan kreator sebelum dicairkan.

### 🛠️ Admin
- **Dashboard Operasional:** Memantau seluruh metrik platform (total transaksi, jumlah user aktif, performa campaign).
- **Final Approval (Level 2):** Validasi akhir dari submission yang telah disetujui Brand, untuk mencegah manipulasi dan memproses pemindahan saldo.
- **Manajemen Pengguna:** CRUD lengkap untuk semua user.
- **Manajemen Transaksi & Payout:** Memproses permintaan pencairan dana (Withdrawal) dari kreator dan memantau riwayat transaksi masuk (Top-up).
- **Broadcast & Notifikasi:** Mengirimkan pesan siaran langsung ke semua user.
- **Pengaturan Platform:** Mengatur parameter sistem secara dinamis (seperti biaya potongan platform).

---

## Prasyarat Sistem

Sebelum menginstal ClipHub, pastikan sistem Anda memenuhi persyaratan berikut:
- **PHP** >= 8.2
- **Composer** (Package Manager PHP)
- **Node.js** dan **npm**
- **Database** MySQL / MariaDB (disarankan **Laragon** untuk Windows)
- **Python** >= 3.9 (Dibutuhkan untuk AI Smart Cropping)
- **FFmpeg** (Dibutuhkan untuk merender video hasil potongan)
- **yt-dlp** (Dibutuhkan untuk mengunduh video sumber dari YouTube)

---

## Panduan Instalasi Lengkap

Agar aplikasi berjalan tanpa eror, ikuti langkah-langkah instalasi berikut dengan teliti.

#### 1. Kloning Repository
Buka terminal dan jalankan:
```bash
git clone https://github.com/mrayhanz/cliphub.git
cd cliphub
```

#### 2. Instalasi Dependensi PHP & Frontend
```bash
composer install
npm install
```

#### 3. Konfigurasi Environment (`.env`)
Salin file konfigurasi bawaan:
```bash
# Untuk Windows
copy .env.example .env

# Untuk Linux / macOS
cp .env.example .env
```
⚠️ **PENTING:** Buka file `.env` yang baru dibuat. Pastikan tidak ada kredensial asli (Production) yang tersisa. Sesuaikan bagian database dengan server lokal Anda:
```env
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=cliphub
DB_USERNAME=root
DB_PASSWORD=
```
*Buat database kosong bernama `cliphub` di phpMyAdmin / HeidiSQL sebelum lanjut.*

#### 4. Generate App Key & Jalankan Migrasi
```bash
php artisan key:generate
php artisan migrate:fresh --seed
```
> `migrate:fresh --seed` akan menghapus seluruh data yang ada dan mengisinya dengan akun demo serta konfigurasi bawaan (settings).

#### 5. Storage Link (Wajib)
Jalankan perintah ini agar gambar profil, bukti analytics, dan video hasil kliping bisa diakses oleh browser:
```bash
php artisan storage:link
```

---

## Konfigurasi Tambahan & API Keys

Buka kembali file `.env` Anda dan lengkapi bagian ini jika ingin menjalankan fitur spesifik:

### 1. Midtrans (Untuk Top-up Brand)
```env
MIDTRANS_SERVER_KEY=your_sandbox_server_key
MIDTRANS_CLIENT_KEY=your_sandbox_client_key
MIDTRANS_IS_PRODUCTION=false
MIDTRANS_IS_SANITIZED=true
MIDTRANS_IS_3DS=true
```

### 2. Google OAuth (Untuk Login via Google)
```env
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret
GOOGLE_REDIRECT_URI=http://localhost:8000/auth/google/callback
```

### 3. AI Auto-Clipper (FFmpeg, yt-dlp, Groq) ⚠️ (RAWAN EROR JIKA TERLEWAT)
Karena file *binary* (exe/pyd) berukuran besar dan di-ignore oleh Git, Anda perlu memastikan sistem Anda memiliki *tools* pemrosesan video.

1. Buat akun di [Groq Cloud](https://console.groq.com/) dan dapatkan API Key.
2. Install **FFmpeg** secara global di OS Anda, atau letakkan `ffmpeg.exe` di dalam folder project dan setting jalurnya.
3. Install **yt-dlp** secara global.
4. Update `.env`:
```env
GROQ_API_KEY=your_groq_api_key_here

# (Opsional) Jika FFmpeg / yt-dlp TIDAK terinstall secara global, 
# arahkan PATH-nya secara spesifik ke file exe-nya:
FFMPEG_BIN_PATH=C:\path\to\ffmpeg.exe
YTDLP_BIN_PATH=C:\path\to\yt-dlp.exe
YT_COOKIES_PATH=C:\path\to\cookies.txt
```

---

## Menjalankan Aplikasi

ClipHub membutuhkan beberapa *service* agar berjalan sempurna (Server Web, Frontend, dan Queue Pekerja Belakang Layar untuk proses video).

Cara paling instan (menjalankan semua secara serentak):
```bash
composer run dev
```

**Alternatif Manual (Buka 3 terminal terpisah):**
```bash
# Terminal 1: Menjalankan Laravel
php artisan serve

# Terminal 2: Menjalankan Vite (Tailwind / Frontend)
npm run dev

# Terminal 3: Menjalankan Pekerja Antrean (Penting untuk rendering video AI)
php artisan queue:listen --tries=1 --timeout=0
```

Buka aplikasi di browser: `http://localhost:8000`

---

## Akun Demo

Database *seeder* telah menyiapkan akun untuk pengujian:

| Role | Email | Password |
|------|-------|----------|
| Admin | admin@cliphub.com | password |
| Brand | brand@cliphub.com | password |
| Kreator | kreator@cliphub.com | password |

---

## Struktur Database Utama

Berikut adalah rangkuman arsitektur database ClipHub saat ini:

| Tabel | Deskripsi |
|-------|-----------|
| `users` | Data akun, profil, *balance* (saldo), detail bank, dan *Google OAuth ID*. |
| `campaigns` | Proyek dari Brand: *budget total*, *harga per-1k views*, platform, kuota partisipan, dsb. |
| `campaign_participants` | Daftar Kreator yang *Join* ke sebuah Campaign. |
| `submissions` | Klaim dari Kreator berisi *link video* & *screenshot analytics*, status *two-level approval*. |
| `transactions` | **Buku besar (Ledger) keuangan**. Mencatat semua arus kas: Top-up (Deposit), Reward masuk, dan Tarik Dana (Withdrawal/Payout). |
| `withdrawals` | Permintaan tarik dana dari Kreator yang harus diproses oleh Admin. |
| `clips` | Riwayat dan antrean pemotongan video AI Auto-Clipper. |
| `settings` | Pengaturan *global* dinamis yang dapat diubah admin tanpa merombak kode. |
| `notifications` | Sistem peringatan *real-time* ke *user* spesifik. |
| `broadcasts` | Pengumuman/Siaran langsung dari admin ke seluruh *user*. |

---

## Alur Bisnis & Budget

### 1. Sistem Manajemen Budget
- Brand hanya bisa menyetujui *reward* jika **Budget Sisa** campaign dan **Saldo Dompet** mencukupi.
- Jika Brand menyetujui (Approve Level 1), budget campaign terpotong.
- Jika Admin menyetujui (Final Approve Level 2), barulah Saldo Brand dikurangi dan dana langsung dialihkan ke Saldo Kreator.

### 2. Two-Level Approval Submission
- **Level 1 (Brand):** Mengecek kesesuaian konten dengan brief dan memverifikasi bukti penonton.
- **Level 2 (Admin):** Validasi akhir sebagai pihak penengah (*escrow*) sebelum pencairan saldo untuk menjamin keabsahan transaksi.
