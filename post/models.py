import uuid
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Post(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.ForeignKey('category.Category', on_delete=models.CASCADE, related_name='category')
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='owner')
    currency = models.CharField(max_length=10, default='KGS')
    condition = models.CharField(max_length=50, choices=[('new', 'Новый'), ('used', 'Б/у')])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    views = models.IntegerField(default=0)


    def __str__(self):
        return f"{self.title} ({self.price} {self.currency})"