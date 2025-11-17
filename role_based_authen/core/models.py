from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Profile(models.Model):
    ROLES_CHOICES = [
        ('admin','Admin'),
        ('organization','Organization'),
        ('user','User'),
    ]

    user = models.OneToOneField(User,on_delete=models.Model)
    role = models.CharField(max_length=20, choices=ROLES_CHOICES)

    def __str__(self):
        return f"{self.user.username} > {self.role}"