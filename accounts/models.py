from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

class User(AbstractUser):
    ROLE_CHOICES = [
        ('s-admin','Super Admin'),
        ('admin','Admin'),
        ('vc','VC'),
        ('hr','HR'),
        ('chairman','Chairman'),
        ('customer','Customer'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')
    phone = models.CharField(max_length=20, blank=True)
    designation = models.CharField(max_length=100, blank=True)
    def is_super_admin(self):
        return self.role == 's-admin' or self.is_superuser

class UserActivity(models.Model):
    user = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
    action = models.CharField(max_length=50)  # login / logout
    timestamp = models.DateTimeField(default=timezone.now)
    ip = models.CharField(max_length=100, blank=True, null=True)
    def __str__(self):
        return f"{self.user.username} - {self.action} at {self.timestamp}"
