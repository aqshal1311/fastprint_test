import requests
import hashlib
from datetime import datetime
from typing import Dict, Any, Optional


class FastprintAPIClient:
    """
    Client untuk mengakses API FastPrint Recruitment dengan authentication.
    """
    
    BASE_URL = "https://recruitment.fastprint.co.id/tes/api_tes_programmer"
    
    def __init__(self):
        self.session = requests.Session()
        self.is_logged_in = False
    
    @staticmethod
    def generate_password(username: str) -> str:
        """
        Generate MD5 password dengan format: bisacoding-hari-bulan-2digit_tahun
        
        Args:
            username: Username yang digunakan (untuk referensi)
            
        Returns:
            MD5 hash dari password
        """
        today = datetime.now()
        day = f"{today.day:02d}"
        month = f"{today.month:02d}"
        year = str(today.year)[-2:]  # Ambil 2 digit terakhir tahun
        
        password_plain = f"bisacoding-{day}-{month}-{year}"
        password_md5 = hashlib.md5(password_plain.encode()).hexdigest()
        
        return password_md5
    
    def login(self, username: str) -> bool:
        """
        Login ke API menggunakan username dan password yang di-generate.
        
        Args:
            username: Username untuk login
            
        Returns:
            True jika login berhasil, False jika gagal
        """
        try:
            password = self.generate_password(username)
            
            # Prepare login data
            login_data = {
                'username': username,
                'password': password
            }
            
            # Send login request
            response = self.session.post(
                self.BASE_URL,
                data=login_data,
                timeout=10
            )
            
            response.raise_for_status()
            
            # Check cookies untuk verifikasi login
            if self.session.cookies:
                self.is_logged_in = True
                print(f"✓ Login berhasil untuk user: {username}")
                print(f"Cookies: {dict(self.session.cookies)}")
                return True
            else:
                print(f"⚠ Login mungkin gagal - tidak ada cookies")
                # Cek response content juga
                if response.text:
                    self.is_logged_in = True
                    return True
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"✗ Error login: {str(e)}")
            return False
    
    def get_products(self) -> Optional[Dict[str, Any]]:
        """
        Mengambil data produk dari API setelah login.
        
        Returns:
            Dictionary berisi data produk dalam JSON, atau None jika gagal
        """
        if not self.is_logged_in:
            print("✗ Belum login. Silakan login terlebih dahulu.")
            return None
        
        try:
            response = self.session.get(
                self.BASE_URL,
                timeout=10
            )
            
            response.raise_for_status()
            
            # Return JSON response
            data = response.json()
            return data
            
        except requests.exceptions.RequestException as e:
            print(f"✗ Error mengambil data: {str(e)}")
            return None
        except ValueError as e:
            print(f"✗ Error parsing JSON: {str(e)}")
            return None
    
    def fetch_data(self, username: str) -> Optional[Dict[str, Any]]:
        """
        Fungsi kombinasi: login dan mengambil data produk.
        
        Args:
            username: Username untuk login
            
        Returns:
            Dictionary berisi data produk dalam JSON
        """
        if not self.login(username):
            return None
        
        return self.get_products()
    
    def close(self):
        """Close session."""
        self.session.close()


# Fungsi convenience untuk penggunaan cepat
def fetch_fastprint_data(username: str) -> Optional[Dict[str, Any]]:
    """
    Fungsi helper untuk mengambil data dari API FastPrint.
    
    Usage:
        data = fetch_fastprint_data('username_anda')
        
    Args:
        username: Username untuk login
        
    Returns:
        Dictionary berisi data produk dalam JSON
    """
    client = FastprintAPIClient()
    try:
        return client.fetch_data(username)
    finally:
        client.close()
