"""
Dokumentasi: Berbagai Cara Implementasi Tombol Hapus dengan JavaScript Confirm di Django

Berikut adalah 6 cara implementasi tombol hapus dengan JavaScript confirmation
yang umum digunakan dalam Django templates.
"""

# ============================================================================
# CARA 1: Form dengan Event Listener (RECOMMENDED)
# ============================================================================
"""
<form method="post" id="deleteForm">
    {% csrf_token %}
    <button type="submit" class="btn btn-danger">
        🗑️ Hapus Produk
    </button>
</form>

<script>
document.getElementById('deleteForm').addEventListener('submit', function(e) {
    const productName = "{{ product.nama_produk }}";
    const confirmed = confirm(
        `Apakah Anda yakin ingin menghapus:\n\n"${productName}"?`
    );
    
    if (!confirmed) {
        e.preventDefault();  // Cancel form submission
    }
});
</script>

KELEBIHAN:
✓ Standard dan clean
✓ Cross-browser compatible
✓ Mudah di-maintain
✓ Support CSRF token
✓ Professional approach

KEKURANGAN:
✗ Memerlukan sedikit JavaScript
"""


# ============================================================================
# CARA 2: Direct Link dengan onclick (SIMPLE)
# ============================================================================
"""
<a href="{% url 'products:delete_product' product.id_produk %}" 
   class="btn btn-danger"
   onclick="return confirm('Yakin hapus?')">
    🗑️ Hapus
</a>

KELEBIHAN:
✓ Sangat simple
✓ Tidak perlu form
✓ Cocok untuk action cepat

KEKURANGAN:
✗ Pesan default dan agak generic
✗ Tidak bisa menggunakan POST dengan CSRF
✗ Pesan tidak bisa dikustomisasi banyak
"""


# ============================================================================
# CARA 3: Button dengan Custom Function (FLEXIBLE)
# ============================================================================
"""
<button class="btn btn-danger"
        onclick="deleteProduct('{{ product.nama_produk }}', {{ product.id_produk }})">
    🗑️ Hapus Produk
</button>

<script>
function deleteProduct(productName, productId) {
    // Tampilkan custom confirmation
    const message = `Apakah Anda yakin ingin menghapus:\n\n"${productName}"?\n\nAksi ini tidak dapat dibatalkan!`;
    
    if (confirm(message)) {
        // Redirect ke delete URL
        window.location.href = `/products/${productId}/delete/`;
    }
}
</script>

KELEBIHAN:
✓ Pesan bisa dikustomisasi sepenuhnya
✓ Mudah ditambah logic tambahan
✓ Fleksibel dan reusable

KEKURANGAN:
✗ Tidak ideal untuk POST dengan CSRF
✗ Perlu simple_redirect atau GET method
"""


# ============================================================================
# CARA 4: Data Attributes dengan Event Delegation (SCALABLE)
# ============================================================================
"""
<!-- Multiple items dengan class yang sama -->
<button class="btn btn-danger delete-product-btn"
        data-product-id="{{ product.id_produk }}"
        data-product-name="{{ product.nama_produk }}">
    🗑️ Hapus
</button>

<script>
// Single event listener untuk semua delete buttons
document.addEventListener('click', function(e) {
    if (e.target.classList.contains('delete-product-btn')) {
        const productId = e.target.dataset.productId;
        const productName = e.target.dataset.productName;
        
        if (confirm(`Apakah Anda yakin ingin menghapus:\n\n"${productName}"?`)) {
            window.location.href = `/products/${productId}/delete/`;
        }
    }
});
</script>

KELEBIHAN:
✓ Scalable - satu event listener untuk banyak items
✓ Professional dan efficient
✓ Mudah dikustomisasi
✓ Clean code

KEKURANGAN:
✗ Sedikit lebih kompleks dari cara 1-3
"""


# ============================================================================
# CARA 5: Form Hidden dengan POST (PRODUCTION READY)
# ============================================================================
"""
<!-- Visible button -->
<button type="button" class="btn btn-danger"
        onclick="confirmAndDelete('{{ product.nama_produk }}', 'deleteForm{{ product.id_produk }}')">
    🗑️ Hapus Produk
</button>

<!-- Hidden form untuk POST request -->
<form id="deleteForm{{ product.id_produk }}" 
      method="post" 
      action="{% url 'products:delete_product' product.id_produk %}"
      style="display:none;">
    {% csrf_token %}
</form>

<script>
function confirmAndDelete(productName, formId) {
    if (confirm(`Apakah Anda yakin ingin menghapus:\n\n"${productName}"?`)) {
        // Submit hidden form
        document.getElementById(formId).submit();
    }
}
</script>

KELEBIHAN:
✓ POST method - lebih aman
✓ CSRF token included
✓ Production-ready
✓ Django best practice

KEKURANGAN:
✗ Agak kompleks dengan hidden form
"""


# ============================================================================
# CARA 6: Form dengan Dinamis Data (ADVANCED)
# ============================================================================
"""
<form method="post" id="deleteForm">
    {% csrf_token %}
    <input type="hidden" id="productId" value="{{ product.id_produk }}">
    <input type="hidden" id="productName" value="{{ product.nama_produk }}">
    <button type="submit" class="btn btn-danger">
        🗑️ Hapus Produk
    </button>
</form>

<script>
document.getElementById('deleteForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const productName = document.getElementById('productName').value;
    const productId = document.getElementById('productId').value;
    
    const confirmed = confirm(
        `PERINGATAN: Anda akan menghapus:\n\n"${productName}"\n\n` +
        `ID: ${productId}\n\n` +
        `Aksi ini TIDAK DAPAT DIBATALKAN. Lanjutkan?`
    );
    
    if (confirmed) {
        this.submit();
    }
});
</script>

KELEBIHAN:
✓ Data dari input tersembunyi
✓ Pesan detail dan informatif
✓ Safe dengan CSRF
✓ Professional UX

KEKURANGAN:
✗ Lebih verbose
"""


# ============================================================================
# RECOMMENDATIONS BY USE CASE
# ============================================================================
"""
1. Simple CRUD dengan single delete button:
   → Gunakan CARA 1 (Form + Event Listener)
   
2. List dengan multiple delete buttons:
   → Gunakan CARA 4 (Data Attributes + Event Delegation)
   
3. Perlu tampilan professional:
   → Gunakan CARA 5 atau 6 (Form Hidden + POST)
   
4. Ingin custom styling dan animation:
   → Gunakan CARA 3 atau 4 dengan styling tambahan

5. Quick admin action:
   → Gunakan CARA 2 (Direct Link)

BEST PRACTICE UMUM:
✓ Selalu gunakan POST method untuk delete
✓ Include CSRF token
✓ Tampilkan informasi produk sebelum delete
✓ Double confirmation (page confirm + JS confirm)
✓ Disable button setelah click pertama
✓ Show loading indicator
✓ Log siapa yang delete apa dan kapan
✓ Pertimbangkan soft delete daripada permanent delete
"""


# ============================================================================
# DJANGO VIEW EXAMPLE
# ============================================================================
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Produk

def delete_product(request, id_produk):
    '''
    Function-based view untuk menghapus produk
    Support GET (tampilkan confirmation page) dan POST (hapus)
    '''
    product = get_object_or_404(Produk, id_produk=id_produk)
    
    if request.method == 'POST':
        product_name = product.nama_produk
        product.delete()
        messages.success(
            request,
            f'✓ Produk "{product_name}" berhasil dihapus!'
        )
        return redirect('products:product_list')
    
    # GET request - show confirmation page
    context = {'product': product}
    return render(request, 'products/product_confirm_delete.html', context)
"""


# ============================================================================
# DJANGO URLS EXAMPLE
# ============================================================================
"""
from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('<int:id_produk>/delete/', views.delete_product, name='delete_product'),
]
"""


# ============================================================================
# HTML TEMPLATE EXAMPLES (COPY-PASTE READY)
# ============================================================================

EXAMPLE_1_FORM_CONFIRMATION = """
<!-- CARA 1: Form + JavaScript Confirm (RECOMMENDED) -->
<form method="post" action="{% url 'products:delete_product' product.id_produk %}" id="deleteForm">
    {% csrf_token %}
    <button type="submit" class="btn btn-danger">
        🗑️ Hapus Produk
    </button>
</form>

<script>
document.getElementById('deleteForm').addEventListener('submit', function(e) {
    const productName = "{{ product.nama_produk }}";
    const confirmed = confirm(
        `Apakah Anda yakin ingin menghapus:\\n\\n"${productName}"?\\n\\nAksi ini tidak dapat dibatalkan!`
    );
    
    if (!confirmed) {
        e.preventDefault();
    }
});
</script>
"""

EXAMPLE_2_INLINE_CONFIRM = """
<!-- CARA 2: Inline onclick (SIMPLE) -->
<a href="{% url 'products:delete_product' product.id_produk %}" 
   class="btn btn-danger"
   onclick="return confirm('Yakin hapus {{ product.nama_produk }}?')">
    🗑️ Hapus
</a>
"""

EXAMPLE_3_CUSTOM_FUNCTION = """
<!-- CARA 3: Custom Function (FLEXIBLE) -->
<button type="button" class="btn btn-danger"
        onclick="deleteProduct('{{ product.nama_produk }}', {{ product.id_produk }})">
    🗑️ Hapus Produk
</button>

<script>
function deleteProduct(productName, productId) {
    if (confirm(`Apakah Anda yakin ingin menghapus "${productName}"?`)) {
        window.location.href = `{% url 'products:delete_product' 'ID' %}`.replace('ID', productId);
    }
}
</script>
"""

EXAMPLE_4_DATA_ATTRIBUTES = """
<!-- CARA 4: Data Attributes (SCALABLE) -->
<button type="button" class="btn btn-danger delete-btn"
        data-product-id="{{ product.id_produk }}"
        data-product-name="{{ product.nama_produk }}">
    🗑️ Hapus
</button>

<script>
document.addEventListener('click', function(e) {
    if (e.target.classList.contains('delete-btn')) {
        const productId = e.target.dataset.productId;
        const productName = e.target.dataset.productName;
        
        if (confirm(`Apakah Anda yakin ingin menghapus "${productName}"?`)) {
            window.location.href = `/products/${productId}/delete/`;
        }
    }
});
</script>
"""

EXAMPLE_5_HIDDEN_FORM = """
<!-- CARA 5: Hidden Form (PRODUCTION READY) -->
<button type="button" class="btn btn-danger"
        onclick="confirmDelete('{{ product.nama_produk }}', 'deleteForm')">
    🗑️ Hapus
</button>

<form id="deleteForm" method="post" action="{% url 'products:delete_product' product.id_produk %}" style="display:none;">
    {% csrf_token %}
</form>

<script>
function confirmDelete(productName, formId) {
    if (confirm(`Apakah Anda yakin ingin menghapus "${productName}"?`)) {
        document.getElementById(formId).submit();
    }
}
</script>
"""
