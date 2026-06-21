from sqlalchemy import Column, String, Integer, Boolean, Text, DateTime, func, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from db import Base

class Category(Base):
    __tablename__ = 'category'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(50), nullable=False)

    products = relationship('Product', back_populates='category') #category.products.all


class Product(Base):
    __tablename__ = 'products'
    
    id = Column(Integer, primary_key=True)
    category_id = Column(Integer, ForeignKey('category.id', ondelete='CASCADE'))   # product.category.title
    title = Column(String(50), nullable=False)
    desc = Column(Text)
    price = Column(Numeric(10, 2), nullable=False)
    is_active = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())
    
    category = relationship("Category", back_populates='products') #product.category.title
    comments = relationship('Comment', back_populates='product')
    

class Comment(Base):
    __tablename__ = 'comments'
    
    id = Column(Integer, primary_key=True)
    user = Column(String(20), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id', ondelete='CASCADE'))
    text = Column(String(120))
    
    product = relationship('Product', back_populates='comments')