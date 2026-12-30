from django.db import models
from django.contrib.auth import get_user_model
# Create your models here.

User = get_user_model()

class Category(models.Model):
    name = models.CharField(max_length=150)



class Book(models.Model):
    STATUS_CHOICES = [
        ("avialible", "AVIALIBLE"),
        ("not_avialible", "NOT AVIALIBLE"),
    ]

    TYPE_CHOICES = [
        ("owner", "OWNER"),
        ("rented", "RENTED"),
    ] 
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    author = models.CharField(max_length=100)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    available_copies = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=5, decimal_places=2)
    book_type = models.CharField(choices=TYPE_CHOICES, default="owner")
    status = models.CharField(choices=STATUS_CHOICES, default="not_avialible")
    created_at = models.DateTimeField(auto_now_add=True)




