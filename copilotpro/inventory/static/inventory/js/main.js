// Main JavaScript for Inventory Management System

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        var alerts = document.querySelectorAll('.alert');
        alerts.forEach(function(alert) {
            var bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);

    // Product search functionality
    initializeProductSearch();
    
    // Stock level indicators
    updateStockIndicators();
    
    // Form validation
    initializeFormValidation();
    
    // AJAX form submissions
    initializeAjaxForms();
});

// Product search with autocomplete
function initializeProductSearch() {
    const searchInput = document.getElementById('product-search');
    if (searchInput) {
        let searchTimeout;
        
        searchInput.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            const query = this.value.trim();
            
            if (query.length >= 2) {
                searchTimeout = setTimeout(() => {
                    searchProducts(query);
                }, 300);
            } else {
                hideSearchResults();
            }
        });
        
        // Hide results when clicking outside
        document.addEventListener('click', function(e) {
            if (!searchInput.contains(e.target)) {
                hideSearchResults();
            }
        });
    }
}

function searchProducts(query) {
    fetch(`/api/products/search/?q=${encodeURIComponent(query)}`)
        .then(response => response.json())
        .then(data => {
            displaySearchResults(data.products);
        })
        .catch(error => {
            console.error('Search error:', error);
        });
}

function displaySearchResults(products) {
    let resultsContainer = document.getElementById('search-results');
    
    if (!resultsContainer) {
        resultsContainer = document.createElement('div');
        resultsContainer.id = 'search-results';
        resultsContainer.className = 'position-absolute bg-white border rounded shadow-sm w-100';
        resultsContainer.style.zIndex = '1000';
        resultsContainer.style.top = '100%';
        resultsContainer.style.maxHeight = '300px';
        resultsContainer.style.overflowY = 'auto';
        
        const searchInput = document.getElementById('product-search');
        searchInput.parentNode.style.position = 'relative';
        searchInput.parentNode.appendChild(resultsContainer);
    }
    
    if (products.length === 0) {
        resultsContainer.innerHTML = '<div class="p-3 text-muted">No products found</div>';
        return;
    }
    
    const html = products.map(product => `
        <div class="search-result-item p-2 border-bottom" data-product-id="${product.id}">
            <div class="d-flex justify-content-between">
                <div>
                    <strong>${product.name}</strong>
                    <br>
                    <small class="text-muted">SKU: ${product.sku}</small>
                </div>
                <div class="text-end">
                    <small>Stock: ${product.stock}</small>
                    <br>
                    <small>$${product.price}</small>
                </div>
            </div>
        </div>
    `).join('');
    
    resultsContainer.innerHTML = html;
    
    // Add click handlers to search results
    resultsContainer.querySelectorAll('.search-result-item').forEach(item => {
        item.addEventListener('click', function() {
            const productId = this.dataset.productId;
            window.location.href = `/products/${productId}/`;
        });
    });
}

function hideSearchResults() {
    const resultsContainer = document.getElementById('search-results');
    if (resultsContainer) {
        resultsContainer.remove();
    }
}

// Update stock level indicators
function updateStockIndicators() {
    document.querySelectorAll('[data-stock-level]').forEach(element => {
        const current = parseInt(element.dataset.currentStock);
        const minimum = parseInt(element.dataset.minimumStock);
        const indicator = element.querySelector('.stock-indicator');
        
        if (indicator) {
            indicator.classList.remove('low', 'medium', 'high');
            
            if (current <= minimum) {
                indicator.classList.add('low');
            } else if (current <= minimum * 1.5) {
                indicator.classList.add('medium');
            } else {
                indicator.classList.add('high');
            }
        }
    });
}

// Form validation
function initializeFormValidation() {
    const forms = document.querySelectorAll('.needs-validation');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            
            form.classList.add('was-validated');
        });
    });
}

// AJAX form submissions
function initializeAjaxForms() {
    const ajaxForms = document.querySelectorAll('.ajax-form');
    
    ajaxForms.forEach(form => {
        form.addEventListener('submit', function(event) {
            event.preventDefault();
            submitAjaxForm(this);
        });
    });
}

function submitAjaxForm(form) {
    const formData = new FormData(form);
    const submitBtn = form.querySelector('button[type="submit"]');
    const originalText = submitBtn.textContent;
    
    // Show loading state
    submitBtn.disabled = true;
    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processing...';
    
    fetch(form.action, {
        method: 'POST',
        body: formData,
        headers: {
            'X-CSRFToken': getCsrfToken(),
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showAlert('success', data.message || 'Operation completed successfully');
            if (data.redirect) {
                window.location.href = data.redirect;
            }
        } else {
            showAlert('danger', data.message || 'An error occurred');
            displayFormErrors(form, data.errors);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showAlert('danger', 'An unexpected error occurred');
    })
    .finally(() => {
        // Reset button state
        submitBtn.disabled = false;
        submitBtn.textContent = originalText;
    });
}

function getCsrfToken() {
    return document.querySelector('[name=csrfmiddlewaretoken]').value;
}

function showAlert(type, message) {
    const alertContainer = document.getElementById('alert-container') || document.body;
    const alert = document.createElement('div');
    alert.className = `alert alert-${type} alert-dismissible fade show`;
    alert.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    alertContainer.insertBefore(alert, alertContainer.firstChild);
    
    // Auto-hide after 5 seconds
    setTimeout(() => {
        const bsAlert = new bootstrap.Alert(alert);
        bsAlert.close();
    }, 5000);
}

function displayFormErrors(form, errors) {
    // Clear previous errors
    form.querySelectorAll('.invalid-feedback').forEach(feedback => {
        feedback.textContent = '';
    });
    form.querySelectorAll('.is-invalid').forEach(field => {
        field.classList.remove('is-invalid');
    });
    
    // Display new errors
    for (const [fieldName, fieldErrors] of Object.entries(errors)) {
        const field = form.querySelector(`[name="${fieldName}"]`);
        if (field) {
            field.classList.add('is-invalid');
            const feedback = field.parentNode.querySelector('.invalid-feedback') || 
                           field.parentNode.appendChild(document.createElement('div'));
            feedback.className = 'invalid-feedback';
            feedback.textContent = fieldErrors.join(', ');
        }
    }
}

// Utility functions
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

function formatDate(dateString) {
    return new Intl.DateTimeFormat('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    }).format(new Date(dateString));
}

// Confirmation dialogs
function confirmAction(message, callback) {
    if (confirm(message)) {
        callback();
    }
}

// Export functionality
function exportTable(tableId, filename = 'export.csv') {
    const table = document.getElementById(tableId);
    if (!table) return;
    
    const rows = Array.from(table.querySelectorAll('tr'));
    const csv = rows.map(row => {
        const cells = Array.from(row.querySelectorAll('th, td'));
        return cells.map(cell => cell.textContent.trim()).join(',');
    }).join('\n');
    
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
    window.URL.revokeObjectURL(url);
}

// Print functionality
function printPage() {
    window.print();
}

// Dashboard refresh
function refreshDashboard() {
    location.reload();
}
