from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from .models import Produk, Status, Kategori
from .forms import ProdukForm


def product_list(request):
    """
    Function-based view untuk menampilkan daftar produk dengan filter kategori dan status
    Menampilkan semua produk dengan berbagai status: Bisa Dijual, Habis, Pre-Order
    """
    # Mulai dengan semua produk
    products = Produk.objects.all()
    
    # Filter berdasarkan status jika ada parameter
    status_id = request.GET.get('status')
    selected_status = None
    
    if status_id:
        try:
            selected_status = Status.objects.get(id_status=status_id)
            products = products.filter(status_id=selected_status)
        except Status.DoesNotExist:
            pass
    
    # Filter berdasarkan kategori jika ada parameter
    kategori_id = request.GET.get('kategori')
    selected_kategori = None
    
    if kategori_id:
        try:
            selected_kategori = Kategori.objects.get(id_kategori=kategori_id)
            products = products.filter(kategori_id=selected_kategori)
        except Kategori.DoesNotExist:
            pass
    
    products = products.order_by('nama_produk')
    
    # Ambil semua kategori dan status untuk dropdown filter
    all_categories = Kategori.objects.all().order_by('nama_kategori')
    all_statuses = Status.objects.all().order_by('nama_status')
    
    context = {
        'products': products,
        'total_products': products.count(),
        'all_categories': all_categories,
        'all_statuses': all_statuses,
        'selected_kategori': selected_kategori,
        'selected_status': selected_status,
    }
    
    return render(request, 'products/product_list.html', context)


def add_product(request):
    """
    Function-based view untuk menambah produk baru dengan ModelForm
    Menampilkan form dengan validasi dan error messages
    """
    if request.method == 'POST':
        form = ProdukForm(request.POST)
        if form.is_valid():
            # Simpan produk
            product = form.save()
            messages.success(
                request,
                f'✓ Produk "{product.nama_produk}" berhasil ditambahkan!'
            )
            return redirect('products:product_list')
        else:
            # Form tidak valid, tampilkan error
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ProdukForm()
    
    context = {
        'form': form,
        'page_title': 'Tambah Produk Baru',
    }
    
    return render(request, 'products/product_form.html', context)


def delete_product(request, id_produk):
    """
    Function-based view untuk menghapus produk
    Support GET (tampilkan konfirmasi) dan POST (hapus)
    """
    product = get_object_or_404(Produk, id_produk=id_produk)
    
    if request.method == 'POST':
        product_name = product.nama_produk
        product.delete()
        messages.success(
            request,
            f'✓ Produk "{product_name}" berhasil dihapus!'
        )
        return redirect('products:product_list')
    
    context = {
        'product': product,
        'page_title': 'Hapus Produk',
    }
    
    return render(request, 'products/product_confirm_delete.html', context)

