from fastapi import APIRouter, Depends
import products.crud as crud
from db import get_db
from sqlalchemy.orm import Session
from products.schema import CategorySchema, ProductSchema, ProductUpdateSchema

router = APIRouter()

@router.post('/create-category')
def create_category_router(data:CategorySchema, session: Session = Depends(get_db)):
    return crud.create_category(data, session)

@router.get('/detail-category/{category_id}')
def detail_category_router(category_id: int, session: Session = Depends(get_db)):
    return crud.detail_category(category_id, session)

@router.patch('/update-category/{category_id}')
def update_category_router(category_id: int, data: CategorySchema, session: Session = Depends(get_db)):
    return crud.update_category(category_id, data, session)

@router.delete('/delete-category/{category_id}')
def delete_category_router(category_id: int, session: Session = Depends(get_db)):
    return crud.delete_category(category_id, session)

#PRODUCT

@router.post('/create-product')
def create_product_router(data:ProductSchema, session: Session = Depends(get_db)):
    return crud.create_product(data, session)


@router.patch('/update-product/{product_id}')
def update_product_router(product_id: int, data: ProductUpdateSchema, session: Session = Depends(get_db)):
    return crud.update_product(product_id, data, session)