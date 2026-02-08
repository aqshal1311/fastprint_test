from django import forms
from .models import Produk


class ProdukForm(forms.ModelForm):
    class Meta:
        model = Produk
        fields = ['nama_produk', 'harga', 'kategori_id', 'status_id']
        widgets = {
            'nama_produk': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan nama produk',
                'required': True,
            }),
            'harga': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan harga (angka)',
                'min': '0',
                'step': '1',
                'required': True,
            }),
            'kategori_id': forms.Select(attrs={
                'class': 'form-control',
            }),
            'status_id': forms.Select(attrs={
                'class': 'form-control',
            }),
        }

    def clean_nama_produk(self):
        """Validasi nama_produk harus diisi dan tidak kosong"""
        nama_produk = self.cleaned_data.get('nama_produk')
        
        if not nama_produk:
            raise forms.ValidationError(
                'Nama produk wajib diisi!',
                code='required'
            )
        
        if len(nama_produk.strip()) == 0:
            raise forms.ValidationError(
                'Nama produk tidak boleh hanya berisi spasi!',
                code='whitespace'
            )
        
        if len(nama_produk) < 3:
            raise forms.ValidationError(
                'Nama produk minimal 3 karakter!',
                code='too_short'
            )
        
        return nama_produk

    def clean_harga(self):
        """Validasi harga harus berupa angka dan positif"""
        harga = self.cleaned_data.get('harga')
        
        if harga is None or harga == '':
            raise forms.ValidationError(
                'Harga wajib diisi!',
                code='required'
            )
        
        try:
            harga_int = int(harga)
        except (ValueError, TypeError):
            raise forms.ValidationError(
                'Harga harus berupa angka!',
                code='invalid'
            )
        
        if harga_int < 0:
            raise forms.ValidationError(
                'Harga tidak boleh negatif!',
                code='negative'
            )
        
        if harga_int == 0:
            raise forms.ValidationError(
                'Harga harus lebih dari 0!',
                code='zero'
            )
        
        return harga_int

    def clean_kategori_id(self):
        """Validasi kategori_id harus dipilih"""
        kategori_id = self.cleaned_data.get('kategori_id')
        
        if not kategori_id:
            raise forms.ValidationError(
                'Kategori wajib dipilih!',
                code='required'
            )
        
        return kategori_id

    def clean_status_id(self):
        """Validasi status_id harus dipilih"""
        status_id = self.cleaned_data.get('status_id')
        
        if not status_id:
            raise forms.ValidationError(
                'Status wajib dipilih!',
                code='required'
            )
        
        return status_id
