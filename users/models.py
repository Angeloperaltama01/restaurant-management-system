from django.db import models
from django.conf import settings


class Role(models.Model):
    ROLE_CHOICES = [
        ('front_desk', 'Front Desk'),
        ('housekeeping', 'Housekeeping'),
        ('manager', 'Manager'),
        ('guest', 'Guest'),
    ]
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    role = models.CharField(
        max_length=20, choices=ROLE_CHOICES, default='guest')
