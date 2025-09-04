from django.urls import path
from . import views

app_name = "catalog"

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),

    # Спочатку конкретний маршрут
    path('category/first/', views.first_category, name='first_category'),
    # Потім динамічний зі slug
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),

    path('product/<slug:slug>/buy/', views.order_create, name='order_create'),
]
