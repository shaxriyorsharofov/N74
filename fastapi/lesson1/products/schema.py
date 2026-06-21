from pydantic import BaseModel, Field
from typing import Optional
from decimal import Decimal
from products.models import Product, Category, Comment

#data = request.data
#title = date.get('title')

#title = data.title


class CategorySchema(BaseModel):
    title:str = Field(max_length=40)
    

class ProductSchema(BaseModel):
    title:str = Field(max_length=40)
    desc:Optional[str] = None
    price:Decimal 
    category_id:int
    is_active: Optional[bool] = Field(default=False)
    
    class Meta:
        from_atributes=True
        
        
class ProductUpdateSchema(ProductSchema):
    title:Optional[str] = None
    price:Optional[Decimal] = None
    category_id:Optional[int] = None
    
    class Meta:
        from_atributes=True