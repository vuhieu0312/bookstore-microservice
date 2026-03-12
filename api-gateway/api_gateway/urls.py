"""
URL configuration for api_gateway project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    # Books
    path('books/', views.book_list, name='book_list'),
    path('books/<int:pk>/delete/', views.book_delete, name='book_delete'),
    # Customers
    path('customers/', views.customer_list, name='customer_list'),
    # Cart
    path('cart/<int:customer_id>/', views.view_cart, name='view_cart'),
    # Staff
    path('staff/', views.staff_list, name='staff_list'),
    path('staff/<int:pk>/delete/', views.staff_delete, name='staff_delete'),
    # Managers
    path('managers/', views.manager_list, name='manager_list'),
    path('managers/<int:pk>/delete/', views.manager_delete, name='manager_delete'),
    # Catalog
    path('catalog/', views.catalog_list, name='catalog_list'),
    path('catalog/<int:pk>/delete/', views.catalog_delete, name='catalog_delete'),
    # Orders
    path('orders/', views.order_list, name='order_list'),
    path('orders/<int:pk>/delete/', views.order_delete, name='order_delete'),
    # Payments
    path('payments/', views.payment_list, name='payment_list'),
    # Shipments
    path('shipments/', views.shipment_list, name='shipment_list'),
    # Reviews
    path('reviews/', views.review_list, name='review_list'),
    path('reviews/<int:pk>/delete/', views.review_delete, name='review_delete'),
    # Recommendations
    path('recommendations/', views.recommendations, name='recommendations'),
    # ── USER-FACING ROUTES ────────────────────────────────────────────────────
    path('shop/', views.shop, name='shop'),
    path('book/<int:pk>/', views.book_detail_view, name='book_detail'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('my-cart/', views.my_cart, name='my_cart'),
    path('add-to-cart/<int:book_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('order-success/<int:pk>/', views.order_success, name='order_success'),
    path('my-orders/', views.my_orders, name='my_orders'),
    # ── STAFF PORTAL ──────────────────────────────────────────────────────────
    path('staff-dashboard/', views.staff_dashboard, name='staff_dashboard'),
    path('staff-portal/books/', views.staff_portal_books, name='staff_portal_books'),
    path('staff-portal/orders/', views.staff_portal_orders, name='staff_portal_orders'),
    path('staff-portal/shipments/', views.staff_portal_shipments, name='staff_portal_shipments'),
    # ── MANAGER PORTAL ────────────────────────────────────────────────────────
    path('manager-dashboard/', views.manager_dashboard, name='manager_dashboard'),
    path('manager-portal/books/', views.manager_portal_books, name='manager_portal_books'),
    path('manager-portal/staff/', views.manager_portal_staff, name='manager_portal_staff'),
    path('manager-portal/orders/', views.manager_portal_orders, name='manager_portal_orders'),
    path('manager-portal/catalog/', views.manager_portal_catalog, name='manager_portal_catalog'),
]
