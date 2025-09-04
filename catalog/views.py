
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Category, Product
from .forms import OrderForm

# 1) Home
def home(request):
    context = {
        "links": [
            ("Список товарів", "catalog:product_list"),
            ("Категорія (перша)", "catalog:first_category"),
        ]
    }
    return render(request, "catalog/home.html", context)

# 2) Product list
def product_list(request):
    products = Product.objects.select_related('category').all()
    return render(request, "catalog/product_list.html", {"products": products})

# 3) Product detail + кнопка "Купити"
def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, "catalog/product_detail.html", {"product": product})

# 4) Category detail (демо: беремо за slug)
def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = category.products.all()
    return render(request, "catalog/category_detail.html", {"category": category, "products": products})

# Зручний ярлик для першої категорії (щоб було 5 в'юшок загалом)
def first_category(request):
    category = Category.objects.order_by('id').first()
    if not category:
        return render(request, "catalog/category_detail.html", {"category": None, "products": []})
    return redirect('catalog:category_detail', slug=category.slug)

# 5) Order create — після "Купити" перенаправляємо сюди
def order_create(request, slug):
    product = get_object_or_404(Product, slug=slug)
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.product = product
            order.save()
            return render(request, "catalog/order_success.html", {"product": product, "order": order})
    else:
        form = OrderForm()
    return render(request, "catalog/order_form.html", {"product": product, "form": form})
