from django.contrib import admin
from django.urls import path
from app.views import CategoryListCreate, CategoryDetail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('categories/', CategoryListCreate.as_view()),
    path('categories/<int:pk>/', CategoryDetail.as_view()),
]
