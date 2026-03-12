from django.contrib import admin
from django.urls import path
from app.views import ShipmentListCreate, ShipmentDetail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('shipments/', ShipmentListCreate.as_view()),
    path('shipments/<int:pk>/', ShipmentDetail.as_view()),
]
