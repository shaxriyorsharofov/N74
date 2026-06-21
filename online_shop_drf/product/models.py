from django.db import models
from category.models import Category
from accounts.models import CustomUser
from django.utils.text import slugify
import uuid
from shared.models import BaseModel
# Create your models here.


class Product(BaseModel):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    short_desc = models.CharField(max_length=50)
    desc = models.TextField()
    quantitty = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='products')
    
    
    class Meta:
        db_table  = 'product'
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            temp_slug = f"{slugify(self.title)}-{str(uuid.uuid4())[-5:]}"
            while Category.objects.filter(slug = temp_slug).exists():
                temp_slug += str(uuid.uuid4())[-1]
            self.slug = temp_slug   
            
        super().save(*args, **kwargs)
        
        

class Image(BaseModel):
    image = models.ImageField(upload_to='product/', default='product/default.png')
    is_main = models.BooleanField(default=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    
    def __str__(self):
        return self.product.title
    
    class Meta:
        db_table = 'image'
        
        
        

        
        