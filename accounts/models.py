from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class Role(models.Model):
    name = models.CharField(max_length=50, unique=True)


    def __str__(self):
        return self.name
    


class Permission(models.Model):
    name = models.CharField(max_length=50)
    code = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.code
    


class CustomUser(AbstractUser):
    roles = models.ManyToManyField(Role, related_name="users", blank=True)


Role.permissions = models.ManyToManyField(
    Permission,
    related_name="roles",
    blank=True
)

    
