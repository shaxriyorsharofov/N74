from db import get_db
from sqlalchemy.orm import Session
from fastapi import Depends, APIRouter
from user.auth import signup
from user.schema import UserSchema

router = APIRouter()



@router.post('/signup')
def signup_router(data: UserSchema, session : Session = Depends(get_db)):
    return signup(data, session)
