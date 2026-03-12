from django.contrib import admin
from django.urls import path
from app.views import ReviewListCreate, ReviewDetail, BookReviews

urlpatterns = [
    path('admin/', admin.site.urls),
    path('reviews/', ReviewListCreate.as_view()),
    path('reviews/<int:pk>/', ReviewDetail.as_view()),
    path('reviews/book/<int:book_id>/', BookReviews.as_view()),
]
