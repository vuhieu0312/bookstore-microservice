from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class BookCategory(models.Model):
    """Associates a book (by ID) with a category."""
    book_id = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='book_categories')

    class Meta:
        unique_together = ('book_id', 'category')

    def __str__(self):
        return f"Book {self.book_id} -> {self.category.name}"
