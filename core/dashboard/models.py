from django.db import models
from django.contrib.auth.models import User

# KITA HAPUS IMPORT CRYPTOGRAPHY SEMENTARA AGAR TIDAK ERROR BASECONV
# from django_cryptography.fields import encrypt 

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # Perbaikan tanda kurung yang double tadi
    total_balance = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    preferred_currency = models.CharField(max_length=3, default='IDR')

    def __str__(self):
        return f"Profile {self.user.username}"

class Category(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "Categories" # Biar di admin tulisannya benar

class Transaction(models.Model):
    TRANSACTION_TYPES = (
        ('IN', 'Income'),
        ('OUT', 'Expense'),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    
    # KITA UBAH INI: Hapus fungsi encrypt() agar server bisa jalan di Python 3.14
    amount = models.DecimalField(max_digits=12, decimal_places=2) 
    
    description = models.TextField()
    date = models.DateField()
    type = models.CharField(max_length=3, choices=TRANSACTION_TYPES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.type} - {self.description[:20]}"

class Budget(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    amount_limit = models.DecimalField(max_digits=12, decimal_places=2)
    month = models.DateField()

    def __str__(self):
        return f"{self.category.name} Limit - {self.month.strftime('%B %Y')}"