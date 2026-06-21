from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=13, blank=True, null=True, unique=True)
    email = models.EmailField(blank=True, null=True, unique=True)
    
    def __str__(self):
        return f"{self.id} | {self.username}"
    
        
    
    
