from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.db.models import Q, Sum, F
from django.utils import timezone
from .models import Product, Category, Supplier, StockMovement, PurchaseOrder
from .forms import ProductForm, StockMovementForm, PurchaseOrderForm
import json


def dashboard(request):
    """Dashboard view with key metrics"""
    total_products = Product.objects.filter(is_active=True).count()
    low_stock_products = Product.objects.filter(
        quantity_in_stock__lte=F('minimum_stock_level'),
        is_active=True
    ).count()
    total_stock_value = Product.objects.filter(is_active=True).aggregate(
        total_value=Sum(F('quantity_in_stock') * F('cost_price'))
    )['total_value'] or 0
    
    recent_movements = StockMovement.objects.select_related('product', 'user').order_by('-created_at')[:10]
    
    context = {
        'total_products': total_products,
        'low_stock_products': low_stock_products,
        'total_stock_value': total_stock_value,
        'recent_movements': recent_movements,
    }
    return render(request, 'inventory/dashboard.html', context)


def product_list(request):
    """List all products with search and filtering"""
    products = Product.objects.select_related('category', 'supplier').filter(is_active=True)
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(sku__icontains=search_query) |
            Q(barcode__icontains=search_query)
        )
    
    # Category filter
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)
    
    # Low stock filter
    low_stock = request.GET.get('low_stock')
    if low_stock:
        products = products.filter(quantity_in_stock__lte=F('minimum_stock_level'))
    
    # Pagination
    paginator = Paginator(products, 20)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    
    categories = Category.objects.all()
    
    context = {
        'products': products,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
        'low_stock_filter': low_stock,
    }
    return render(request, 'inventory/product_list.html', context)


def product_detail(request, product_id):
    """Product detail view with stock movements"""
    product = get_object_or_404(Product, id=product_id)
    stock_movements = product.stock_movements.select_related('user').order_by('-created_at')[:20]
    
    context = {
        'product': product,
        'stock_movements': stock_movements,
    }
    return render(request, 'inventory/product_detail.html', context)


@login_required
def add_product(request):
    """Add new product"""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Product "{product.name}" added successfully.')
            return redirect('product_detail', product_id=product.id)
    else:
        form = ProductForm()
    
    return render(request, 'inventory/add_product.html', {'form': form})


@login_required
def edit_product(request, product_id):
    """Edit existing product"""
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, f'Product "{product.name}" updated successfully.')
            return redirect('product_detail', product_id=product.id)
    else:
        form = ProductForm(instance=product)
    
    return render(request, 'inventory/edit_product.html', {'form': form, 'product': product})


@login_required
def stock_adjustment(request, product_id):
    """Adjust stock for a product"""
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        form = StockMovementForm(request.POST)
        if form.is_valid():
            movement = form.save(commit=False)
            movement.product = product
            movement.user = request.user
            movement.previous_quantity = product.quantity_in_stock
            
            # Calculate new quantity based on movement type
            if movement.movement_type == 'IN':
                movement.new_quantity = product.quantity_in_stock + movement.quantity
            elif movement.movement_type == 'OUT':
                movement.new_quantity = product.quantity_in_stock - movement.quantity
                if movement.new_quantity < 0:
                    messages.error(request, 'Insufficient stock for this operation.')
                    return render(request, 'inventory/stock_adjustment.html', {'form': form, 'product': product})
            else:  # ADJUSTMENT
                movement.new_quantity = movement.quantity
            
            movement.save()
            
            # Update product stock
            product.quantity_in_stock = movement.new_quantity
            product.save()
            
            messages.success(request, f'Stock updated for "{product.name}".')
            return redirect('product_detail', product_id=product.id)
    else:
        form = StockMovementForm()
    
    return render(request, 'inventory/stock_adjustment.html', {'form': form, 'product': product})


def low_stock_alert(request):
    """View products with low stock"""
    low_stock_products = Product.objects.filter(
        quantity_in_stock__lte=F('minimum_stock_level'),
        is_active=True
    ).select_related('category', 'supplier')
    
    context = {
        'products': low_stock_products,
    }
    return render(request, 'inventory/low_stock_alert.html', context)


# API Views for AJAX requests
def product_search_api(request):
    """API endpoint for product search (AJAX)"""
    query = request.GET.get('q', '')
    products = Product.objects.filter(
        Q(name__icontains=query) | Q(sku__icontains=query),
        is_active=True
    )[:10]
    
    data = [
        {
            'id': product.id,
            'name': product.name,
            'sku': product.sku,
            'stock': product.quantity_in_stock,
            'price': float(product.unit_price)
        }
        for product in products
    ]
    
    return JsonResponse({'products': data})


def stock_levels_api(request):
    """API endpoint for stock levels chart data"""
    products = Product.objects.filter(is_active=True).values('name', 'quantity_in_stock', 'minimum_stock_level')[:20]
    
    data = {
        'labels': [p['name'] for p in products],
        'current_stock': [p['quantity_in_stock'] for p in products],
        'minimum_stock': [p['minimum_stock_level'] for p in products],
    }
    
    return JsonResponse(data)
