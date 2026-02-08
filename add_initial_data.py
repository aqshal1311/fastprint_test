import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fastprint_test.settings')
django.setup()

from products.models import Kategori, Status

# Tambah Kategori
kategori_list = ['Elektronik', 'Pakaian', 'Makanan', 'Minuman', 'Alat Tulis']
for nama in kategori_list:
    Kategori.objects.get_or_create(nama_kategori=nama)
    print(f"✓ Kategori '{nama}' ditambahkan")

# Tambah Status
status_list = ['Bisa Dijual', 'Tidak Bisa Dijual', 'Pre-Order', 'Habis']
for nama in status_list:
    Status.objects.get_or_create(nama_status=nama)
    print(f"✓ Status '{nama}' ditambahkan")

print("\n✓ Data awal berhasil ditambahkan!")
