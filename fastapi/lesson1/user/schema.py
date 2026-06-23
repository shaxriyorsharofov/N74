from pydantic import BaseModel



class UserSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: str
    password: str
    confirm_password: str
    
    
class LoginSchema(BaseModel):
    username: str
    password: str
