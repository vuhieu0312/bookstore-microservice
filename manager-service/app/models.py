from django.db import models


class Manager(models.Model):
    DEPARTMENT_CHOICES = [
        ('operations', 'Operations'),
        ('sales', 'Sales'),
        ('hr', 'Human Resources'),
        ('it', 'IT'),
        ('finance', 'Finance'),
    ]
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES, default='operations')
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.name} – {self.department}"
