from django.db import models
from django.contrib.auth import get_user_model
from core.models import Category
from django.utils import timezone
import calendar

User = get_user_model()

class Budget(models.Model):
    PERIOD_CHOICES = [
        ('monthly', 'Ежемесячно'),
        ('yearly', 'Ежегодно'),
    ]
    
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    period = models.CharField(max_length=10, choices=PERIOD_CHOICES, default='monthly')
    period_year = models.IntegerField(default=timezone.now().year)
    period_month = models.IntegerField(default=timezone.now().month, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    class Meta:
        unique_together = ['category', 'user', 'period_year', 'period_month']
    
    @property
    def spent(self):
        if self.period == 'monthly':
            transactions = self.category.transaction_set.filter(
                user=self.user,
                date__year=self.period_year,
                date__month=self.period_month
            )
        else:
            transactions = self.category.transaction_set.filter(
                user=self.user,
                date__year=self.period_year
            )
        return sum(t.amount for t in transactions.filter(type='expense'))
    
    @property
    def remaining(self):
        return max(0, self.amount - self.spent)
    
    @property
    def progress(self):
        if self.amount == 0:
            return 0
        return min(100, (self.spent / self.amount) * 100)
    
    def __str__(self):
        return f"{self.category.name}: {self.amount} ({self.spent}/{self.remaining})"
