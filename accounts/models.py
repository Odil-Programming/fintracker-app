from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    CURRENCY_CHOICES = [
        ('USD', 'US Dollar $'),
        ('EUR', 'Euro €'),
        ('RUB', 'Russian Ruble ₽'),
        ('UZS', 'Uzbek Som сўм'),
    ]
    
    default_currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default='USD')
    monthly_budget = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    
    def __str__(self):
        return self.username
