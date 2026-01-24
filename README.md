# Aplikasi Web MBKM - Django

Aplikasi web untuk pendaftaran program Merdeka Belajar - Kampus Merdeka (MBKM) dengan fitur lengkap.
Video Website : https://drive.google.com/drive/u/0/folders/1Pt00QpJm4Q_AezYOqE19-yYmj4dhFILG

[![Tonton Video Tutorial](https://img.youtube.com)](https://www.youtube.com/watch?v=G99794W2tO8)



## Fitur

### ✨ Fitur Utama

- **Login & Authentication**: Sistem autentikasi untuk mahasiswa dan admin
- **Form Pendaftaran**: Form dengan validasi lengkap (Nama, NIM, Semester, Divisi)
- **Dashboard Mahasiswa**: Menampilkan info mahasiswa yang terdaftar
- **Dashboard Admin**: Monitoring dan list semua pendaftar
- **Responsive Design**: Tampilan optimal di desktop, tablet, dan mobile
- **Dark/Light Mode**: Toggle tema gelap dan terang dengan penyimpanan preferensi

### 📋 Validasi Form

- Nama: Minimal 3 karakter
- NIM: Harus berupa angka dan unik
- Semester: Hanya boleh semester 2, 4, atau 6
- Divisi: Required field
- Password: Validasi Django default (minimal 8 karakter, tidak terlalu umum)

### 🎨 Design

- Modern gradient UI dengan animasi halus
- Responsive breakpoints untuk semua ukuran layar
- Theme toggle (Light/Dark mode) dengan local storage
- Card-based layout
- Interactive hover effects

## Teknologi

- **Backend**: Django 6.0.1
- **Database**: SQLite (untuk development)
- **Frontend**: HTML5, CSS3 (CSS Variables), Vanilla JavaScript
- **Python**: 3.x

## Instalasi & Setup

### 1. Activate Virtual Environment

```bash
# Windows
.\venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Admin

```bash
.\venv\Scripts\python.exe manage.py shell
```

```bash
from django.contrib.auth.models import User
```

```bash
User.objects.create_superuser('[USERNAME]', [EMAIL_ADDRESS]', '[PASSWORD]')
```

### 5. Run Development Server

```bash
python manage.py runserver
```

Aplikasi akan berjalan di: `http://127.0.0.1:8000/`

## Struktur Project

```bash
Test MBKM/
├── config/                 # Project configuration
│   ├── settings.py        # Django settings
│   ├── urls.py            # Root URL configuration
│   └── wsgi.py, asgi.py   # Server configuration
├── apps/                  # Main application
│   ├── models.py          # Mahasiswa model
│   ├── views.py           # View functions
│   ├── forms.py           # Registration form with validation
│   ├── admin.py           # Django admin configuration
│   ├── urls.py            # App URL patterns
│   ├── templates/         # HTML templates
│   │   ├── base.html      # Base template with theme toggle
│   │   ├── landing.html   # Landing page
│   │   ├── register.html  # Registration form
│   │   ├── login.html     # Login page
│   │   ├── mahasiswa_dashboard.html  # Student dashboard
│   │   └── admin_dashboard.html      # Admin monitoring
│   ├── static/            # Static files directory
│   │   ├── css/           # CSS files
│   │   └── js/            # JavaScript files
│   └── migrations/        # Database migrations
├── manage.py              # Django management script
└── requirements.txt       # Python dependencies
```

## Penggunaan

### Untuk Mahasiswa

1. **Registrasi**:

   - Kunjungi halaman landing `/`
   - Klik "Daftar Sekarang"
   - Isi form dengan data lengkap
   - Username, Nama, NIM, Semester (2/4/6), Divisi, Password

2. **Login**:

   - Gunakan username dan password yang telah dibuat
   - Setelah login, akan diarahkan ke dashboard mahasiswa

3. **Dashboard**:
   - Lihat informasi pendaftaran Anda
   - Nama, NIM, Semester, Divisi, Tanggal Daftar

### Untuk Admin

1. **Create Admin Account**:

```bash
.\venv\Scripts\python.exe manage.py shell
```

```bash
from django.contrib.auth.models import User
```

```bash
User.objects.create_superuser('[USERNAME]', [EMAIL_ADDRESS]', '[PASSWORD]')
```

2. **Login**:

   - Login menggunakan akun superuser
   - Akan otomatis diarahkan ke dashboard admin

3. **Monitoring**:
   - Lihat semua pendaftar
   - Filter berdasarkan semester
   - Search berdasarkan nama, NIM, atau divisi
   - Lihat statistik total pendaftar

### Django Admin Panel

Akses admin panel di: `http://127.0.0.1:8000/admin/`

- Manage users
- CRUD operations untuk data Mahasiswa
- View pendaftar dengan filter dan search

## Database Schema

### Model: Mahasiswa

- `user` (OneToOneField ke User)
- `nama` (CharField, max 200)
- `nim` (CharField, unique, harus angka)
- `semester` (IntegerField, choices: 2, 4, 6)
- `divisi` (CharField, max 100)
- `tanggal_daftar` (DateTimeField, auto)

### SQL Schema

```sql
CREATE TABLE apps_mahasiswa (
    id INTEGER PRIMARY KEY,
    user_id INTEGER UNIQUE REFERENCES auth_user(id),
    nama VARCHAR(200),
    nim VARCHAR(20) UNIQUE,
    semester INTEGER CHECK (semester IN (2, 4, 6)),
    divisi VARCHAR(100),
    tanggal_daftar TIMESTAMP
);
```

## Fitur Keamanan

- CSRF Protection (enabled by default)
- Password hashing (Django default)
- Login required decorators
- Form validation (client-side & server-side)
- Unique NIM constraint
- Role-based access control (mahasiswa vs admin)

## Responsive Design

Layout otomatis menyesuaikan untuk:

- **Desktop**: Full grid layout, semua fitur visible
- **Tablet**: 2-column grid, compact navigation
- **Mobile**: Single column, stacked layout, full-width buttons

## Dark Mode

- Toggle button di navbar
- Preference disimpan di localStorage
- Smooth transition animation
- CSS Variables untuk easy theming

## Customization

### Landing Page Content

Edit file `apps/templates/landing.html` untuk mengisi konten:

- Deskripsi program MBKM
- Program yang tersedia
- Keuntungan
- Persyaratan
- Timeline
- Kontak
- FAQ

### Styling

Semua styling ada di inline CSS dalam templates. Untuk centralized CSS:

1. Buat file di `apps/static/css/style.css`
2. Load di `base.html` dengan `{% load static %}`
3. Include dengan `<link rel="stylesheet" href="{% static 'css/style.css' %}">`

## Production Deployment

Untuk deployment ke production:

1. Update `settings.py`:

   ```python
   DEBUG = False
   ALLOWED_HOSTS = ['yourdomain.com']
   ```

2. Ganti database dari SQLite ke PostgreSQL/MySQL

3. Setup static files:

   ```bash
   python manage.py collectstatic
   ```

4. Use environment variables untuk SECRET_KEY

5. Setup proper web server (Gunicorn + Nginx)

## Troubleshooting

### Error: ModuleNotFoundError: No module named 'django'

```bash
pip install -r requirements.txt
```

### Migrasi tidak terbuat otomatis

```bash
python manage.py makemigrations apps
python manage.py migrate
```

### Static files tidak load

Pastikan:

- `STATICFILES_DIRS` di settings.py sudah benar
- Path static files benar
- `{% load static %}` di template

## Kontribusi

Konten landing page masih berupa template. Silakan isi dengan:

- Informasi program MBKM institusi Anda
- Timeline pendaftaran
- Persyaratan spesifik
- Kontak person yang bisa dihubungi

## License

Project ini dibuat untuk keperluan pendidikan dan administrasi program MBKM.

```

```
