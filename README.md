# 🚀 Django Tes Junior Programmer - FastPrint

Proyek Django untuk mengelola data produk dengan integrasi API, ModelForm validation, dan admin interface menggunakan MySQL database.

## 📋 Daftar Isi

- [Deskripsi Project](#deskripsi-project)
- [Teknologi yang Digunakan](#teknologi-yang-digunakan)
- [Requirement](#requirement)
- [Instalasi](#instalasi)
- [Setup Database MySQL](#setup-database-mysql)
- [Import Data dari API](#import-data-dari-api)
- [Cara Menjalankan Project](#cara-menjalankan-project)
- [Fitur Utama](#fitur-utama)
- [Struktur Folder](#struktur-folder)
- [Catatan Penting](#catatan-penting)
- [Troubleshooting](#troubleshooting)

---

## 📖 Deskripsi Project

Ini adalah project Django untuk **tes junior programmer** di FastPrint yang mencakup:

- **Management Produk**: Create, Read, Update, Delete (CRUD) operasi untuk produk
- **Kategori & Status**: Managemen kategori dan status produk dengan dropdown
- **API Integration**: Fetch data dari API eksternal (https://recruitment.fastprint.co.id/tes/api_tes_programmer)
- **Form Validation**: ModelForm dengan custom validation rules
- **Admin Interface**: Django admin untuk managemen data
- **Web Interface**: Template HTML dengan styling modern untuk viewing dan managing produk
- **MySQL Database**: Menggunakan MySQL sebagai database backend

**Fitur Lengkap:**
- ✅ 3 Django Models (Produk, Kategori, Status)
- ✅ API Client dengan Session dan MD5 Authentication
- ✅ Management Command untuk import data
- ✅ Function-based Views dengan rendering template
- ✅ ModelForm dengan validasi custom (nama_produk wajib diisi, harga harus angka)
- ✅ Admin interface yang ter-register
- ✅ Responsive HTML templates dengan CSS styling
- ✅ Delete confirmation dengan JavaScript
- ✅ Django messages untuk user feedback
- ✅ Filter produk berdasarkan kategori dan status
- ✅ Dropdown kategori dan status di form tambah produk

---

## 🛠️ Teknologi yang Digunakan

### Backend
- **Django 6.0.2** - Web framework Python
- **Python 3.14+** - Programming language
- **MySQL 8.0** - Database server
- **PyMySQL 1.1.2** - MySQL client library untuk Python

### Frontend
- **HTML5** - Struktur markup
- **CSS3** - Styling dan responsive design
- **JavaScript (Vanilla)** - Interactivity dan confirmation dialogs
- **Bootstrap concepts** - Grid system dan responsive layout (custom implementation)

### Libraries & Tools
- **requests** - HTTP library untuk API calls
- **hashlib** - MD5 password hashing
- **django.forms** - ModelForm untuk form handling
- **django.contrib.humanize** - Format angka dengan koma

---

## 📦 Requirement

Sebelum menginstall, pastikan sudah memiliki:

- **Python 3.8+** (recommended: Python 3.10+)
- **pip** - Python package manager
- **MySQL Server** (Laragon sudah include MySQL)
- **git** (optional, untuk clone repo)

---

## 🔧 Instalasi

### 1. Clone Repository atau Download Project

```bash
# Jika menggunakan git
git clone <repository-url>
cd fastprint_test

# Atau extract zip file yang sudah di-download
cd fastprint_test
```

### 2. Buat Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Atau install secara manual:

```bash
pip install Django==6.0.2
pip install requests
pip install pymysql
```

### 4. Verifikasi Instalasi

```bash
python manage.py --version
```

Expected output: `6.0.2`

---

## 🗄️ Setup Database MySQL

### 1. Buat Database MySQL

Jika menggunakan Laragon, buka MySQL console atau HeidiSQL, lalu jalankan:

```sql
CREATE DATABASE IF NOT EXISTS fastprint_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

Atau menggunakan command line:

```bash
# Windows (Laragon)
C:\laragon\bin\mysql\mysql-8.0.30-winx64\bin\mysql.exe -u root -e "CREATE DATABASE IF NOT EXISTS fastprint_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

# Linux/Mac
mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS fastprint_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

### 2. Konfigurasi Database di Django

File `fastprint_test/settings.py` sudah dikonfigurasi untuk MySQL:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'fastprint_db',
        'USER': 'root',  # Ganti dengan username MySQL Anda
        'PASSWORD': '',  # Ganti dengan password MySQL Anda (Laragon default: kosong)
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}
```

### 3. Apply Migrations

```bash
# Set environment variable untuk menghindari cache
set PYTHONDONTWRITEBYTECODE=1

# Jalankan migrasi
python manage.py migrate
```

### 4. Verifikasi Tabel

Cek apakah tabel sudah dibuat:

```bash
# Windows (Laragon)
C:\laragon\bin\mysql\mysql-8.0.30-winx64\bin\mysql.exe -u root -e "USE fastprint_db; SHOW TABLES;"

# Linux/Mac
mysql -u root -p -e "USE fastprint_db; SHOW TABLES;"
```

### 5. Buat Superuser (Admin Account)

```bash
set PYTHONDONTWRITEBYTECODE=1
python manage.py createsuperuser
```

Atau menggunakan script Python:

```bash
python -c "import os; os.environ['DJANGO_SETTINGS_MODULE']='fastprint_test.settings'; import django; django.setup(); from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.create_superuser('admin', 'admin@example.com', 'admin123')"
```

**Default Credentials:**
- Username: `admin`
- Password: `admin123`

### 6. Tambah Data Kategori dan Status

```bash
python -c "import os; os.environ['DJANGO_SETTINGS_MODULE']='fastprint_test.settings'; import django; django.setup(); from products.models import Kategori, Status; Kategori.objects.get_or_create(nama_kategori='Elektronik'); Kategori.objects.get_or_create(nama_kategori='Pakaian'); Kategori.objects.get_or_create(nama_kategori='Makanan'); Kategori.objects.get_or_create(nama_kategori='Minuman'); Kategori.objects.get_or_create(nama_kategori='Alat Tulis'); Status.objects.get_or_create(nama_status='Bisa Dijual'); Status.objects.get_or_create(nama_status='Habis'); Status.objects.get_or_create(nama_status='Pre-Order'); print('Data kategori dan status berhasil ditambahkan!')"
```

---

## 📡 Import Data dari API

Project ini menyediakan management command untuk import data dari API FastPrint.

### 1. Import Data dengan Default Username

```bash
set PYTHONDONTWRITEBYTECODE=1
python manage.py fetch_and_save_products
```

Command ini akan:
- Fetch data dari API dengan username `programmer` (default)
- Create/Update Kategori
- Create/Update Status
- Create/Update Produk
- Tampilkan summary hasil import

### 2. Import Data dengan Custom Username

```bash
set PYTHONDONTWRITEBYTECODE=1
python manage.py fetch_and_save_products myusername
```

Ganti `myusername` dengan username yang Anda gunakan.

### 3. Import Data dengan Verbose Output

```bash
set PYTHONDONTWRITEBYTECODE=1
python manage.py fetch_and_save_products --verbose
```

Atau kombinasi:

```bash
set PYTHONDONTWRITEBYTECODE=1
python manage.py fetch_and_save_products myusername --verbose
```

Output akan menampilkan:
```
============================================================
Fetching data dari API FastPrint
Username: programmer
============================================================

⏳ Step 1: Mengambil data dari API...
✓ Data berhasil diambil dari API

⏳ Step 2: Processing data...
⏳ Step 3: Menyimpan Kategori...
✓ 5 Kategori tersimpan

⏳ Step 4: Menyimpan Status...
✓ 3 Status tersimpan

⏳ Step 5: Menyimpan Produk...
✓ 15 Produk tersimpan

============================================================
✓ Semua data berhasil disimpan:
  - Kategori: 5
  - Status: 3
  - Produk: 15
============================================================
```

### Catatan API

- **API URL**: `https://recruitment.fastprint.co.id/tes/api_tes_programmer`
- **Authentication**: MD5 password dengan format `bisacoding-DD-MM-YY`
- **Response Format**: JSON dengan keys `kategori`, `status`, `produk`

---

## 🚀 Cara Menjalankan Project

### 1. Aktifkan Virtual Environment

```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 2. Jalankan Development Server

```bash
# Set environment variable
set PYTHONDONTWRITEBYTECODE=1

# Jalankan server
python manage.py runserver
```

Output akan menunjukkan:

```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
February 08, 2026 - 02:27:57
Django version 6.0.2, using settings 'fastprint_test.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### 3. Akses di Browser

Buka browser dan akses:

- **Home**: `http://localhost:8000/`
- **Products List**: `http://localhost:8000/products/`
- **Add Product**: `http://localhost:8000/products/add/`
- **Admin Panel**: `http://localhost:8000/admin/`

### 4. Login ke Admin Panel

Gunakan kredensial yang sudah dibuat:
- Username: `admin`
- Password: `admin123`

### 5. Hentikan Server

Tekan `CTRL + C` di terminal untuk menghentikan server.

---

## ✨ Fitur Utama

### 1. Django Models

**Kategori**
- `id_kategori` - Primary Key (AutoField)
- `nama_kategori` - Nama kategori produk
- `__str__()` - Return nama_kategori

**Status**
- `id_status` - Primary Key (AutoField)
- `nama_status` - Nama status produk
- `__str__()` - Return nama_status

**Produk**
- `id_produk` - Primary Key (AutoField)
- `nama_produk` - Nama produk
- `harga` - Harga dalam integer
- `kategori_id` - Foreign Key ke Kategori (CASCADE)
- `status_id` - Foreign Key ke Status (CASCADE)
- `__str__()` - Return nama_produk

### 2. Admin Interface

Akses di `/admin/` dengan superuser account untuk:
- View, Create, Update, Delete produk
- Filter berdasarkan kategori dan status
- Search berdasarkan nama produk
- List display yang informatif

### 3. Web Views

**Product List View**
- Filter hanya produk dengan status "bisa dijual"
- Order by nama_produk
- Responsive grid layout
- Tombol tambah produk

**Add Product View**
- ModelForm dengan field: nama_produk, harga, kategori_id, status_id
- Validasi real-time
- Error messages informatif
- Success messages setelah save

**Delete Product View**
- Confirmation page sebelum delete
- JavaScript confirm dialog
- Show product details sebelum delete
- Success message setelah delete

### 4. API Client

**Module**: `products/api_client.py`

Class `FastprintAPIClient`:
- `login(username)` - Login dan validasi cookies
- `get_products()` - Fetch data produk
- `fetch_data(username)` - Login + fetch data
- `generate_password()` - Generate MD5 password

Convenience function: `fetch_fastprint_data(username)`

### 5. Management Command

**Command**: `fetch_and_save_products`

Features:
- Auto-create Kategori jika belum ada
- Auto-create Status jika belum ada
- Update or Create produk
- Error handling per item
- Verbose output option
- Django messages

### 6. Form Validation

**ProdukForm** dengan custom validations:

- **nama_produk**:
  - Wajib diisi
  - Min 3 karakter
  - Tidak boleh hanya spasi

- **harga**:
  - Wajib diisi
  - Harus angka
  - Tidak boleh negatif
  - Harus lebih dari 0

- **kategori_id & status_id**:
  - Wajib dipilih

---

## 📁 Struktur Folder

```
fastprint_test/
├── manage.py                          # Django management script
├── db.sqlite3                         # Database file (auto-created)
├── requirements.txt                   # Dependencies list
├── README.md                          # Dokumentasi ini
│
├── fastprint_test/                    # Project settings
│   ├── __init__.py
│   ├── settings.py                    # Settings Django
│   ├── urls.py                        # Main URL routing
│   ├── asgi.py
│   └── wsgi.py
│
└── products/                          # Django app untuk produk
    ├── migrations/                    # Database migrations
    │   ├── __init__.py
    │   └── 0001_initial.py
    ├── management/
    │   └── commands/
    │       ├── __init__.py
    │       └── fetch_and_save_products.py  # Import data command
    ├── templates/products/
    │   ├── product_list.html          # List view template
    │   ├── product_form.html          # Add/edit form template
    │   ├── product_confirm_delete.html # Delete confirmation
    │   └── delete_examples.html       # Examples documentation
    ├── __init__.py
    ├── admin.py                       # Admin registration
    ├── apps.py
    ├── forms.py                       # ModelForm definition
    ├── models.py                      # Models: Produk, Kategori, Status
    ├── urls.py                        # App URL routing
    ├── views.py                       # Views functions
    ├── api_client.py                  # API client class
    ├── DELETE_BUTTON_EXAMPLES.py      # Delete button documentation
    └── tests.py
```

---

## ⚠️ Catatan Penting

### 1. Database MySQL

- Project menggunakan **MySQL 8.0** sebagai database
- Database name: `fastprint_db`
- Pastikan MySQL server sudah running sebelum menjalankan project
- Untuk Laragon, MySQL sudah include dan auto-start
- Jangan commit database credentials ke git

### 2. PyMySQL Configuration

File `fastprint_test/__init__.py` sudah dikonfigurasi untuk patch pymysql:

```python
import pymysql
pymysql.version_info = (2, 2, 1, "final", 0)
pymysql.__version__ = "2.2.1"
pymysql.install_as_MySQLdb()
```

File `manage.py` juga sudah di-patch untuk memastikan pymysql di-load sebelum Django.

### 3. Environment Variable

Untuk menghindari cache Python, selalu gunakan:

```bash
# Windows
set PYTHONDONTWRITEBYTECODE=1

# Linux/Mac
export PYTHONDONTWRITEBYTECODE=1
```

Atau tambahkan di awal setiap command:

```bash
set PYTHONDONTWRITEBYTECODE=1 & python manage.py runserver
```

### 4. Settings Security

Di `fastprint_test/settings.py`:

```python
DEBUG = True              # Set ke False di production!
SECRET_KEY = '...'       # Ganti dengan secret key baru
ALLOWED_HOSTS = []       # Tambah domain saat production

# Database credentials
DATABASES = {
    'default': {
        'USER': 'root',      # Ganti untuk production
        'PASSWORD': '',      # Set password untuk production
    }
}
```

### 5. Password MD5

Password untuk API di-generate secara otomatis dengan format:
```
bisacoding-DD-MM-YY
```

Contoh: `bisacoding-08-02-26` untuk tanggal 8 Februari 2026

MD5 Hash:
```python
import hashlib
password = "bisacoding-08-02-26"
md5_hash = hashlib.md5(password.encode()).hexdigest()
```

### 6. CSRF Token

Semua form POST harus include CSRF token:
```html
<form method="post">
    {% csrf_token %}
    ...
</form>
```

### 7. Virtual Environment

Selalu gunakan virtual environment saat development:
```bash
# Deactivate
deactivate

# Activate kembali
venv\Scripts\activate
```

### 8. Superuser Account

Superuser adalah admin account dengan full permissions:
- Bisa access `/admin/`
- Bisa create, update, delete semua data
- Keep password tetap aman
- Default credentials: `admin` / `admin123`

### 9. Dropdown Kategori dan Status

Form tambah produk sudah dilengkapi dengan dropdown:
- Dropdown kategori otomatis terisi dari tabel `products_kategori`
- Dropdown status otomatis terisi dari tabel `products_status`
- Pastikan data kategori dan status sudah ada di database

### 10. Form Validation

Form produk memiliki validasi:
- **nama_produk**: Wajib diisi, minimal 3 karakter
- **harga**: Harus berupa angka, tidak boleh negatif, harus > 0
- **kategori_id**: Wajib dipilih
- **status_id**: Wajib dipilih
- Pesan error akan ditampilkan jika validasi gagal

### 11. Delete Confirmation

Tombol hapus produk dilengkapi dengan:
- Halaman konfirmasi sebelum hapus
- JavaScript confirm dialog
- Menampilkan detail produk yang akan dihapus
- Success message setelah berhasil dihapus

### 12. Filter Produk

Halaman daftar produk memiliki fitur filter:
- Filter berdasarkan kategori
- Filter berdasarkan status
- Kombinasi filter kategori dan status
- Reset filter untuk menampilkan semua produk

---

## 🔍 Troubleshooting

### Error: mysqlclient 2.2.1 or newer is required

**Solution:**
```bash
# Pastikan pymysql sudah terinstall
pip install pymysql

# Pastikan file __init__.py dan manage.py sudah di-patch
# Jalankan dengan environment variable
set PYTHONDONTWRITEBYTECODE=1
python manage.py runserver
```

### Error: Can't connect to MySQL server

**Solution:**
- Pastikan MySQL server sudah running
- Untuk Laragon: Buka Laragon dan klik "Start All"
- Check MySQL service di Task Manager
- Verify port 3306 tidak digunakan aplikasi lain

### Error: Access denied for user 'root'@'localhost'

**Solution:**
```bash
# Update password di settings.py
# Atau reset password MySQL
# Untuk Laragon, password default adalah kosong
```

### Error: Unknown database 'fastprint_db'

**Solution:**
```bash
# Buat database terlebih dahulu
C:\laragon\bin\mysql\mysql-8.0.30-winx64\bin\mysql.exe -u root -e "CREATE DATABASE fastprint_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

### Error: No such table: products_produk

**Solution:**
```bash
set PYTHONDONTWRITEBYTECODE=1
python manage.py migrate
```

### Error: Cannot assign to ForeignKey

Ini error saat input form jika tidak select kategori/status dengan benar.

**Solution:**
- Pastikan sudah ada Kategori dan Status di database
- Jalankan script untuk menambah data kategori dan status (lihat Setup Database MySQL #6)

### Error: Connection refused to API

**Solution:**
- Check internet connection
- Verify API URL: `https://recruitment.fastprint.co.id/tes/api_tes_programmer`
- Pastikan username dan password benar
- Check firewall settings

### Admin Login Gagal

**Solution:**
```bash
# Buat superuser baru
set PYTHONDONTWRITEBYTECODE=1
python -c "import os; os.environ['DJANGO_SETTINGS_MODULE']='fastprint_test.settings'; import django; django.setup(); from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.filter(username='admin').delete(); User.objects.create_superuser('admin', 'admin@example.com', 'admin123'); print('Superuser created!')"
```

### Port 8000 Sudah Digunakan

**Solution:**
```bash
# Gunakan port berbeda
set PYTHONDONTWRITEBYTECODE=1
python manage.py runserver 8001

# Atau 8080
set PYTHONDONTWRITEBYTECODE=1
python manage.py runserver 8080
```

### Template Not Found

**Solution:**
- Pastikan template file di folder: `products/templates/products/`
- Check nama file: `product_list.html`, `product_form.html`, dll
- Restart development server

### Dropdown Kategori/Status Kosong

**Solution:**
```bash
# Tambah data kategori dan status
set PYTHONDONTWRITEBYTECODE=1
python -c "import os; os.environ['DJANGO_SETTINGS_MODULE']='fastprint_test.settings'; import django; django.setup(); from products.models import Kategori, Status; Kategori.objects.get_or_create(nama_kategori='Elektronik'); Kategori.objects.get_or_create(nama_kategori='Pakaian'); Status.objects.get_or_create(nama_status='Bisa Dijual'); Status.objects.get_or_create(nama_status='Habis'); print('Data berhasil ditambahkan!')"
```

---

## 📚 Dokumentasi Tambahan

Untuk informasi lebih detail, lihat file-file berikut:

- **API Client**: `products/api_client.py` (docstring lengkap)
- **Management Command**: `products/management/commands/fetch_and_save_products.py`
- **Delete Button Examples**: `products/DELETE_BUTTON_EXAMPLES.py`
- **Forms**: `products/forms.py` (validasi detail)
- **Models**: `products/models.py`

---

## 🎓 Learning Resources

### Dokumentasi Official

- [Django Official Docs](https://docs.djangoproject.com/)
- [Django Models](https://docs.djangoproject.com/en/6.0/topics/db/models/)
- [Django Forms](https://docs.djangoproject.com/en/6.0/topics/forms/)
- [Django Templates](https://docs.djangoproject.com/en/6.0/topics/templates/)
- [Django Admin](https://docs.djangoproject.com/en/6.0/ref/contrib/admin/)

### Management Command

- [Custom Management Commands](https://docs.djangoproject.com/en/6.0/howto/custom-management-commands/)

### API & HTTP

- [Requests Library](https://requests.readthedocs.io/)
- [Python hashlib](https://docs.python.org/3/library/hashlib.html)

---

## 📝 License

Project ini adalah bagian dari tes junior programmer FastPrint.

---

## ✉️ Contact & Support

Untuk pertanyaan atau masalah, hubungi:

- **Email**: recruitment@fastprint.co.id
- **Website**: https://www.fastprint.co.id/

---

**Last Updated**: February 8, 2026  
**Django Version**: 6.0.2  
**Python Version**: 3.8+  
**Database**: MySQL 8.0
