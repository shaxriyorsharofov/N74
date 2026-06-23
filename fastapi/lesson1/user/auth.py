from user.models import CustomUser
from user.schema import UserSchema, LoginSchema
from fastapi import status
from fastapi.exceptions import HTTPException
from sqlalchemy.orm import Session
from werkzeug.security import generate_password_hash, check_password_hash


def signup(data: UserSchema, session: Session):
    db_username = session.query(CustomUser).filter(CustomUser.username == data.username).first()
    if db_username:
        raise HTTPException(
            detail='Bu username band',
            status_code=status.HTTP_400_BAD_REQUEST
        )
        
    db_email = session.query(CustomUser).filter(CustomUser.username == data.username).first()
    if db_email:
        raise HTTPException(
            detail='Bu email band',
            status_code=status.HTTP_400_BAD_REQUEST
        )
        
    if data.password != data.confirm_password:
        raise HTTPException(
            detail='Parollar mos emas',
            status_code=status.HTTP_400_BAD_REQUEST
        )
        
    user = CustomUser(
        first_name=data.first_name,
        last_name=data.last_name,
        username=data.username,
        email=data.email,
        password=generate_password_hash(data.password)
    )
    
    session.add(user)
    session.commit()
    session.refresh(user)
    
    return {
        'msg': 'Signup',
        'status': status.HTTP_201_CREATED,
        'username': user.username 
    }
    
    
def login(data: LoginSchema, session: Session):
    user = session.query(CustomUser).filter(CustomUser.username == data.username).first()
    if not user or not check_password_hash(user.password, data.password):
        raise HTTPException(
            detail='Username yoki parol xato',
            status_code=status.HTTP_400_BAD_REQUEST
        )
        
    
    
    
        
    
    
        
