"""
Contoh penggunaan API Client FastPrint
"""

from products.api_client import FastprintAPIClient, fetch_fastprint_data
import json


def example_1_basic_usage():
    """Contoh 1: Penggunaan basic dengan class"""
    print("=" * 60)
    print("CONTOH 1: Penggunaan Basic")
    print("=" * 60)
    
    client = FastprintAPIClient()
    
    # Login dengan username
    username = "programmer"  # Ganti dengan username yang sesuai
    if client.login(username):
        # Ambil data produk
        data = client.get_products()
        if data:
            print("\n✓ Data berhasil diambil:")
            print(json.dumps(data, indent=2, ensure_ascii=False))
        else:
            print("✗ Gagal mengambil data")
    else:
        print("✗ Login gagal")
    
    client.close()


def example_2_convenience_function():
    """Contoh 2: Menggunakan convenience function"""
    print("=" * 60)
    print("CONTOH 2: Menggunakan Convenience Function")
    print("=" * 60)
    
    username = "programmer"  # Ganti dengan username yang sesuai
    data = fetch_fastprint_data(username)
    
    if data:
        print("\n✓ Data berhasil diambil:")
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print("✗ Gagal mengambil data")


def example_3_session_and_cookies():
    """Contoh 3: Menampilkan informasi session dan cookies"""
    print("=" * 60)
    print("CONTOH 3: Session dan Cookies Info")
    print("=" * 60)
    
    client = FastprintAPIClient()
    username = "programmer"  # Ganti dengan username yang sesuai
    
    if client.login(username):
        print("\n✓ Session Information:")
        print(f"  Headers: {dict(client.session.headers)}")
        print(f"  Cookies: {dict(client.session.cookies)}")
        
        data = client.get_products()
        if data:
            print("\n✓ Data berhasil diambil")
            print(f"  Total keys: {len(data)}")
            print(f"  Keys: {list(data.keys())}")
    
    client.close()


if __name__ == "__main__":
    # Jalankan salah satu contoh
    # example_1_basic_usage()
    # example_2_convenience_function()
    # example_3_session_and_cookies()
    
    print("Silakan uncomment salah satu contoh untuk menjalankannya")
