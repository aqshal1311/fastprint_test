import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fastprint_test.settings')
django.setup()

from products.models import Produk, Kategori, Status

# Ambil kategori dan status
elektronik = Kategori.objects.get(nama_kategori='Elektronik')
pakaian = Kategori.objects.get(nama_kategori='Pakaian')
makanan = Kategori.objects.get(nama_kategori='Makanan')
bisa_dijual = Status.objects.get(nama_status='Bisa Dijual')

# Tambah produk contoh
products = [
    {'nama': 'Laptop ASUS', 'harga': 8500000, 'kategori': elektronik, 'status': bisa_dijual},
    {'nama': 'Mouse Wireless', 'harga': 150000, 'kategori': elektronik, 'status': bisa_dijual},
    {'nama': 'Keyboard Mechanical', 'harga': 750000, 'kategori': elektronik, 'status': bisa_dijual},
    {'nama': 'Kaos Polos Hitam', 'harga': 50000, 'kategori': pakaian, 'status': bisa_dijual},
    {'nama': 'Celana Jeans', 'harga': 200000, 'kategori': pakaian, 'status': bisa_dijual},
    {'nama': 'Snack Keripik', 'harga': 15000, 'kategori': makanan, 'status': bisa_dijual},
]

for p in products:
    Produk.objects.get_or_create(
        nama_produk=p['nama'],
        defaults={
            'harga': p['harga'],
            'kategori_id': p['kategori'],
            'status_id': p['status']
        }
    )
    print(f"✓ Produk '{p['nama']}' ditambahkan")

print(f"\n✓ {len(products)} produk contoh berhasil ditambahkan!")
