from django.db import models
from django.contrib.auth.models import User
from datetime import datetime

class category(models.Model):
    name = models.CharField(max_length=100)
    planned = models.DecimalField(max_digits=10, decimal_places=2)
    spent = models.DecimalField(max_digits=10, decimal_places=2)
    remaining = models.DecimalField(max_digits=10, decimal_places=2)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    def __str__(self):
        return self.name

class bank(models.Model):
    name = models.CharField(max_length=100)
    balance = models.DecimalField(max_digits=10, decimal_places=2)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    key = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class transaction(models.Model):
    cat = models.ForeignKey(category, on_delete=models.PROTECT)
    date = models.DateField(default=datetime.now)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    business = models.CharField(max_length=100)
    fromBank = models.ForeignKey(bank, on_delete=models.CASCADE)
    def __str__(self):
        return self.business