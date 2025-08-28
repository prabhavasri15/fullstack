from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('products/', views.product_list, name='product_list'),
    path('products/<int:product_id>/', views.product_detail, name='product_detail'),
    path('products/add/', views.add_product, name='add_product'),
    path('products/<int:product_id>/edit/', views.edit_product, name='edit_product'),
    path('products/<int:product_id>/stock/', views.stock_adjustment, name='stock_adjustment'),
    path('low-stock/', views.low_stock_alert, name='low_stock_alert'),
    
    # API endpoints
    path('api/products/search/', views.product_search_api, name='product_search_api'),
    path('api/stock-levels/', views.stock_levels_api, name='stock_levels_api'),
]
