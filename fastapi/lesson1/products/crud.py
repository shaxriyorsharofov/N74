from fastapi import status
from fastapi.exceptions import HTTPException
from products.schema import CategorySchema, ProductSchema, ProductUpdateSchema
from products.models import Product, Comment, Category
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse


def create_category(data: CategorySchema, session: Session):
    category = Category(title=data.title)
    
    session.add(category)
    session.commit()
    session.refresh(category)
    
    return {
        'msg': 'Category created',
        'status': status.HTTP_201_CREATED,
        'data': category
    }
    
    
    
def detail_category(category_id: int, session: Session):
    category = session.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(detail='Category not found', status_code=status.HTTP_404_NOT_FOUND)
    
    return {
        'msg': 'Category detail',
        'status': status.HTTP_200_OK,
        'data': category
    }


def update_category(category_id: int, data:CategorySchema,  session: Session):
    category = session.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(detail='Category not found', status_code=status.HTTP_404_NOT_FOUND)
    
    category.title = data.title
    
    session.commit()
    session.refresh(category)
    
    return {
        'msg': 'Category updated',
        'status': status.HTTP_200_OK,
        'data': category
    }
    
    
def delete_category(category_id: int, session: Session):
    category = session.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(detail='Category not found', status_code=status.HTTP_404_NOT_FOUND)
    
    session.delete(category)
    session.commit()
        
    return {
        'msg': 'Category deleted',
        'status': status.HTTP_204_NO_CONTENT,
    }
    
    
def create_product(data: ProductSchema, session: Session):
    data = data.model_dump()
        
    product = Product(**data)
    
    session.add(product)
    session.commit()
    session.refresh(product)
    
    return {
        'msg': 'product created',
        'status': status.HTTP_201_CREATED,
        'data': product
    }
    
    
def update_product(product_id: int, data:ProductUpdateSchema,  session: Session):
    product = session.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(detail='product not found', status_code=status.HTTP_404_NOT_FOUND)
    
    data = data.model_dump(exclude_unset=True)
    
    
    
    for i, j in data.items():
        setattr(product, i, j)
    
    
    
    session.commit()
    session.refresh(product)
    
    return {
        'msg': 'product updated',
        'status': status.HTTP_200_OK,
        'data': product
    }
    
    
    
    
    
    
    