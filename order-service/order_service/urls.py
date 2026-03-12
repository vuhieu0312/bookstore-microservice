from django.contrib import admin
from django.urls import path
from app.views import OrderListCreate, OrderDetail, OrderItemListCreate

urlpatterns = [
    path('admin/', admin.site.urls),
    path('orders/', OrderListCreate.as_view()),
    path('orders/<int:pk>/', OrderDetail.as_view()),
    path('order-items/', OrderItemListCreate.as_view()),
]
