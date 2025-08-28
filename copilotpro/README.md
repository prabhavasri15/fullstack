# Inventory Management System

A comprehensive Django-based inventory management system built with Python, MySQL, JavaScript, HTML, and CSS.

## Features

### Core Features
- **Product Management**: Add, edit, view, and manage products
- **Category Management**: Organize products by categories
- **Supplier Management**: Track supplier information
- **Stock Management**: Real-time stock tracking and adjustments
- **Low Stock Alerts**: Automatic notifications for low stock items
- **Purchase Orders**: Create and manage purchase orders
- **Stock Movements**: Track all stock movements with detailed history
- **Dashboard**: Real-time metrics and charts
- **Search & Filter**: Advanced search and filtering capabilities
- **Responsive Design**: Mobile-friendly interface

### Technical Features
- **Django Admin**: Full administrative interface
- **REST API**: RESTful API endpoints for integration
- **AJAX Support**: Dynamic updates without page refresh
- **Bootstrap UI**: Modern, responsive user interface
- **MySQL Database**: Robust data storage
- **Image Upload**: Product image management
- **User Authentication**: Secure login system
- **Pagination**: Efficient data browsing
- **Export Functionality**: Data export capabilities

## Technology Stack

- **Backend**: Django 5.2.5 (Python)
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **UI Framework**: Bootstrap 5
- **Icons**: Font Awesome 6
- **Charts**: Chart.js
- **API**: Django REST Framework

## Installation

### Prerequisites
- Python 3.8+
- MySQL 5.7+ or MySQL 8.0+
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd inventory-management-system
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Database Setup

1. **Create MySQL Database**:
```sql
CREATE DATABASE inventory_management;
CREATE USER 'inventory_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON inventory_management.* TO 'inventory_user'@'localhost';
FLUSH PRIVILEGES;
```

2. **Update Database Settings**:
Edit `inventory_management/settings.py` and update the database configuration:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'inventory_management',
        'USER': 'inventory_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### Step 5: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser
```bash
python manage.py createsuperuser
```

### Step 7: Collect Static Files
```bash
python manage.py collectstatic
```

### Step 8: Run Development Server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` to access the application.

## Usage

### Admin Panel
Access the Django admin panel at `http://127.0.0.1:8000/admin/` to:
- Manage users and permissions
- Add/edit categories and suppliers
- Bulk import/export data
- View system logs

### Main Application
- **Dashboard**: View key metrics and recent activities
- **Products**: Manage product inventory
- **Low Stock**: Monitor items running low
- **Add Product**: Create new product entries

### API Endpoints
- `GET /api/products/search/` - Search products
- `GET /api/stock-levels/` - Get stock level data for charts

## Project Structure

```
inventory_management/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── README.md                # Project documentation
├── inventory_management/     # Main Django project
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── inventory/               # Inventory app
│   ├── models.py            # Database models
│   ├── views.py             # View functions
│   ├── urls.py              # App URL configuration
│   ├── admin.py             # Admin configuration
│   ├── forms.py             # Django forms
│   ├── templates/           # HTML templates
│   │   └── inventory/
│   │       ├── base.html
│   │       ├── dashboard.html
│   │       └── product_list.html
│   └── static/              # Static files
│       └── inventory/
│           ├── css/
│           │   └── style.css
│           └── js/
│               └── main.js
└── media/                   # User uploaded files
    └── products/            # Product images
```

## Database Schema

### Main Models
- **Category**: Product categories
- **Supplier**: Supplier information
- **Product**: Product details and inventory
- **StockMovement**: Stock transaction history
- **PurchaseOrder**: Purchase order management
- **PurchaseOrderItem**: Purchase order line items

### Key Relationships
- Products belong to Categories and Suppliers
- Stock Movements track Product inventory changes
- Purchase Orders contain multiple Purchase Order Items

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## Configuration

### Environment Variables
Create a `.env` file for sensitive settings:
```
SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=inventory_management
DB_USER=inventory_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306
```

### Production Settings
For production deployment:
- Set `DEBUG = False`
- Configure allowed hosts
- Use environment variables for sensitive data
- Set up proper web server (nginx + gunicorn)
- Configure SSL certificates
- Set up backup procedures

## Troubleshooting

### Common Issues

1. **Database Connection Error**:
   - Verify MySQL is running
   - Check database credentials
   - Ensure database exists

2. **Static Files Not Loading**:
   - Run `python manage.py collectstatic`
   - Check static file configuration

3. **Image Upload Issues**:
   - Verify media directory permissions
   - Check MEDIA_ROOT and MEDIA_URL settings

4. **Import Errors**:
   - Ensure all dependencies are installed
   - Check Python path and virtual environment

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Create an issue on GitHub
- Check the documentation
- Review the troubleshooting section

## Changelog

### Version 1.0.0
- Initial release
- Basic inventory management
- Product CRUD operations
- Stock tracking
- Dashboard with metrics
- Responsive design
