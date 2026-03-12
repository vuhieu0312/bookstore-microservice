from django.contrib import admin
from django.urls import path
from app.views import PaymentListCreate, PaymentDetail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('payments/', PaymentListCreate.as_view()),
    path('payments/<int:pk>/', PaymentDetail.as_view()),
]
