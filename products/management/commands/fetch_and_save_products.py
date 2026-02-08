from django.core.management.base import BaseCommand, CommandError
from django.utils.translation import gettext_lazy as _
from products.models import Produk, Kategori, Status
from products.api_client import fetch_fastprint_data
import json


class Command(BaseCommand):
    help = 'Fetch data dari API FastPrint dan simpan ke database'

    def add_arguments(self, parser):
        parser.add_argument(
            'username',
            type=str,
            nargs='?',
            default='programmer',
            help='Username untuk login ke API (default: programmer)'
        )
        parser.add_argument(
            '--verbose',
            action='store_true',
            dest='verbose',
            help='Tampilkan output detail'
        )

    def handle(self, *args, **options):
        username = options['username']
        verbose = options.get('verbose', False)

        self.stdout.write(
            self.style.SUCCESS(f"\n{'='*60}")
        )
        self.stdout.write(
            self.style.SUCCESS(f"Fetching data dari API FastPrint")
        )
        self.stdout.write(
            self.style.SUCCESS(f"Username: {username}")
        )
        self.stdout.write(
            self.style.SUCCESS(f"{'='*60}\n")
        )

        # Step 1: Fetch data dari API
        self.stdout.write(self.style.WARNING("⏳ Step 1: Mengambil data dari API..."))
        data = fetch_fastprint_data(username)

        if not data:
            raise CommandError(
                self.style.ERROR("✗ Gagal mengambil data dari API")
            )

        self.stdout.write(
            self.style.SUCCESS("✓ Data berhasil diambil dari API")
        )

        if verbose:
            self.stdout.write(
                self.style.WARNING(f"\nData received:\n{json.dumps(data, indent=2, ensure_ascii=False)}\n")
            )

        # Step 2: Process data
        self.stdout.write(self.style.WARNING("\n⏳ Step 2: Processing data..."))

        try:
            # Ambil data dari response
            kategori_list = data.get('kategori', [])
            status_list = data.get('status', [])
            produk_list = data.get('produk', [])

            if verbose:
                self.stdout.write(
                    self.style.WARNING(
                        f"Found: {len(kategori_list)} kategori, "
                        f"{len(status_list)} status, "
                        f"{len(produk_list)} produk"
                    )
                )

            # Step 3: Create/Update Kategori
            self.stdout.write(self.style.WARNING("\n⏳ Step 3: Menyimpan Kategori..."))
            kategori_count = 0
            for item in kategori_list:
                try:
                    kategori, created = Kategori.objects.update_or_create(
                        id_kategori=item.get('id_kategori'),
                        defaults={
                            'nama_kategori': item.get('nama_kategori', '')
                        }
                    )
                    if verbose:
                        action = "Created" if created else "Updated"
                        self.stdout.write(
                            f"  {action}: {kategori.nama_kategori}"
                        )
                    kategori_count += 1
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(
                            f"  ✗ Error menyimpan kategori: {str(e)}"
                        )
                    )

            self.stdout.write(
                self.style.SUCCESS(f"✓ {kategori_count} Kategori tersimpan")
            )

            # Step 4: Create/Update Status
            self.stdout.write(self.style.WARNING("\n⏳ Step 4: Menyimpan Status..."))
            status_count = 0
            for item in status_list:
                try:
                    status, created = Status.objects.update_or_create(
                        id_status=item.get('id_status'),
                        defaults={
                            'nama_status': item.get('nama_status', '')
                        }
                    )
                    if verbose:
                        action = "Created" if created else "Updated"
                        self.stdout.write(
                            f"  {action}: {status.nama_status}"
                        )
                    status_count += 1
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(
                            f"  ✗ Error menyimpan status: {str(e)}"
                        )
                    )

            self.stdout.write(
                self.style.SUCCESS(f"✓ {status_count} Status tersimpan")
            )

            # Step 5: Create/Update Produk
            self.stdout.write(self.style.WARNING("\n⏳ Step 5: Menyimpan Produk..."))
            produk_count = 0
            for item in produk_list:
                try:
                    # Ensure kategori exists
                    kategori_id = item.get('kategori_id')
                    if kategori_id:
                        kategori, _ = Kategori.objects.update_or_create(
                            id_kategori=kategori_id,
                            defaults={
                                'nama_kategori': item.get('kategori_nama', f'Kategori {kategori_id}')
                            }
                        )
                    else:
                        kategori = None

                    # Ensure status exists
                    status_id = item.get('status_id')
                    if status_id:
                        status, _ = Status.objects.update_or_create(
                            id_status=status_id,
                            defaults={
                                'nama_status': item.get('status_nama', f'Status {status_id}')
                            }
                        )
                    else:
                        status = None

                    # Create or update produk
                    produk, created = Produk.objects.update_or_create(
                        id_produk=item.get('id_produk'),
                        defaults={
                            'nama_produk': item.get('nama_produk', ''),
                            'harga': item.get('harga', 0),
                            'kategori_id': kategori if kategori else None,
                            'status_id': status if status else None,
                        }
                    )
                    if verbose:
                        action = "Created" if created else "Updated"
                        self.stdout.write(
                            f"  {action}: {produk.nama_produk} (Rp {produk.harga})"
                        )
                    produk_count += 1
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(
                            f"  ✗ Error menyimpan produk {item.get('id_produk')}: {str(e)}"
                        )
                    )

            self.stdout.write(
                self.style.SUCCESS(f"✓ {produk_count} Produk tersimpan")
            )

            # Summary
            self.stdout.write(
                self.style.SUCCESS(f"\n{'='*60}")
            )
            self.stdout.write(
                self.style.SUCCESS(
                    f"✓ Semua data berhasil disimpan:\n"
                    f"  - Kategori: {kategori_count}\n"
                    f"  - Status: {status_count}\n"
                    f"  - Produk: {produk_count}"
                )
            )
            self.stdout.write(
                self.style.SUCCESS(f"{'='*60}\n")
            )

        except Exception as e:
            raise CommandError(
                self.style.ERROR(f"✗ Error processing data: {str(e)}")
            )
