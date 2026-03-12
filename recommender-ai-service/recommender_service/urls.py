from django.contrib import admin
from django.urls import path
from app.views import RecommendationsView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('recommendations/', RecommendationsView.as_view()),
]
