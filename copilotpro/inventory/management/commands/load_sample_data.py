from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from inventory.models import Category, Supplier, Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Load sample data for the inventory management system'

    def handle(self, *args, **options):
        self.stdout.write('Loading sample data...')

        # Create categories
        categories_data = [
            {'name': 'Electronics', 'description': 'Electronic devices and components'},
            {'name': 'Clothing', 'description': 'Apparel and fashion items'},
            {'name': 'Books', 'description': 'Books and educational materials'},
            {'name': 'Home & Garden', 'description': 'Home improvement and garden supplies'},
            {'name': 'Sports', 'description': 'Sports equipment and accessories'},
        ]

        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories[category.name] = category
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create suppliers
        suppliers_data = [
            {
                'name': 'TechSupply Inc.',
                'contact_person': 'John Smith',
                'email': 'john@techsupply.com',
                'phone': '+1-555-0101',
                'address': '123 Tech Street, Silicon Valley, CA'
            },
            {
                'name': 'Fashion Hub',
                'contact_person': 'Sarah Johnson',
                'email': 'sarah@fashionhub.com',
                'phone': '+1-555-0102',
                'address': '456 Fashion Ave, New York, NY'
            },
            {
                'name': 'BookWorld Publishers',
                'contact_person': 'Mike Davis',
                'email': 'mike@bookworld.com',
                'phone': '+1-555-0103',
                'address': '789 Book Lane, Chicago, IL'
            },
            {
                'name': 'HomeMax Suppliers',
                'contact_person': 'Lisa Wilson',
                'email': 'lisa@homemax.com',
                'phone': '+1-555-0104',
                'address': '321 Home Depot Blvd, Atlanta, GA'
            },
            {
                'name': 'SportsPro Equipment',
                'contact_person': 'Tom Brown',
                'email': 'tom@sportspro.com',
                'phone': '+1-555-0105',
                'address': '654 Sports Complex, Denver, CO'
            },
        ]

        suppliers = {}
        for sup_data in suppliers_data:
            supplier, created = Supplier.objects.get_or_create(
                name=sup_data['name'],
                defaults={
                    'contact_person': sup_data['contact_person'],
                    'email': sup_data['email'],
                    'phone': sup_data['phone'],
                    'address': sup_data['address']
                }
            )
            suppliers[supplier.name] = supplier
            if created:
                self.stdout.write(f'Created supplier: {supplier.name}')

        # Create products
        products_data = [
            {
                'name': 'Laptop Computer',
                'description': 'High-performance laptop with 16GB RAM and 512GB SSD',
                'category': 'Electronics',
                'supplier': 'TechSupply Inc.',
                'sku': 'ELEC-LAP-001',
                'barcode': '1234567890123',
                'unit_price': Decimal('899.99'),
                'cost_price': Decimal('650.00'),
                'quantity_in_stock': 25,
                'minimum_stock_level': 10,
                'maximum_stock_level': 50
            },
            {
                'name': 'Wireless Mouse',
                'description': 'Ergonomic wireless mouse with USB receiver',
                'category': 'Electronics',
                'supplier': 'TechSupply Inc.',
                'sku': 'ELEC-MOU-002',
                'barcode': '1234567890124',
                'unit_price': Decimal('29.99'),
                'cost_price': Decimal('18.00'),
                'quantity_in_stock': 5,  # Low stock for demo
                'minimum_stock_level': 20,
                'maximum_stock_level': 100
            },
            {
                'name': 'T-Shirt (Blue)',
                'description': '100% cotton t-shirt in blue color',
                'category': 'Clothing',
                'supplier': 'Fashion Hub',
                'sku': 'CLO-TSH-003',
                'barcode': '1234567890125',
                'unit_price': Decimal('19.99'),
                'cost_price': Decimal('12.00'),
                'quantity_in_stock': 3,  # Low stock for demo
                'minimum_stock_level': 15,
                'maximum_stock_level': 75
            },
            {
                'name': 'Python Programming Book',
                'description': 'Complete guide to Python programming for beginners',
                'category': 'Books',
                'supplier': 'BookWorld Publishers',
                'sku': 'BOO-PYT-004',
                'barcode': '1234567890126',
                'unit_price': Decimal('39.99'),
                'cost_price': Decimal('25.00'),
                'quantity_in_stock': 45,
                'minimum_stock_level': 10,
                'maximum_stock_level': 60
            },
            {
                'name': 'Garden Shovel',
                'description': 'Heavy-duty steel garden shovel with wooden handle',
                'category': 'Home & Garden',
                'supplier': 'HomeMax Suppliers',
                'sku': 'GAR-SHO-005',
                'barcode': '1234567890127',
                'unit_price': Decimal('24.99'),
                'cost_price': Decimal('15.00'),
                'quantity_in_stock': 8,  # Low stock for demo
                'minimum_stock_level': 12,
                'maximum_stock_level': 40
            },
            {
                'name': 'Basketball',
                'description': 'Official size basketball for indoor/outdoor use',
                'category': 'Sports',
                'supplier': 'SportsPro Equipment',
                'sku': 'SPO-BAS-006',
                'barcode': '1234567890128',
                'unit_price': Decimal('34.99'),
                'cost_price': Decimal('22.00'),
                'quantity_in_stock': 30,
                'minimum_stock_level': 15,
                'maximum_stock_level': 60
            },
            {
                'name': 'Smartphone',
                'description': 'Latest smartphone with advanced camera and features',
                'category': 'Electronics',
                'supplier': 'TechSupply Inc.',
                'sku': 'ELEC-PHO-007',
                'barcode': '1234567890129',
                'unit_price': Decimal('699.99'),
                'cost_price': Decimal('450.00'),
                'quantity_in_stock': 18,
                'minimum_stock_level': 8,
                'maximum_stock_level': 35
            },
            {
                'name': 'Jeans (Denim)',
                'description': 'Classic denim jeans in various sizes',
                'category': 'Clothing',
                'supplier': 'Fashion Hub',
                'sku': 'CLO-JEA-008',
                'barcode': '1234567890130',
                'unit_price': Decimal('49.99'),
                'cost_price': Decimal('30.00'),
                'quantity_in_stock': 22,
                'minimum_stock_level': 20,
                'maximum_stock_level': 80
            },
        ]

        for prod_data in products_data:
            product, created = Product.objects.get_or_create(
                sku=prod_data['sku'],
                defaults={
                    'name': prod_data['name'],
                    'description': prod_data['description'],
                    'category': categories[prod_data['category']],
                    'supplier': suppliers[prod_data['supplier']],
                    'barcode': prod_data['barcode'],
                    'unit_price': prod_data['unit_price'],
                    'cost_price': prod_data['cost_price'],
                    'quantity_in_stock': prod_data['quantity_in_stock'],
                    'minimum_stock_level': prod_data['minimum_stock_level'],
                    'maximum_stock_level': prod_data['maximum_stock_level'],
                    'is_active': True
                }
            )
            if created:
                self.stdout.write(f'Created product: {product.name}')

        self.stdout.write(
            self.style.SUCCESS('Successfully loaded sample data!')
        )
        self.stdout.write(
            f'Created {len(categories_data)} categories, {len(suppliers_data)} suppliers, and {len(products_data)} products.'
        )
