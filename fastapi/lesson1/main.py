from fastapi import FastAPI, status
from fastapi.requests import Request
from products.router import router as product_router
from accounts.router import router as router_user



app = FastAPI(title='Lesson1', version='v2', description='Fastapi 1-dars')
app.include_router(product_router, prefix='/product', tags=['Product', 'Comments'])
app.include_router(router_user, prefix='/auth', tags=['Auth'])


@app.get('/')
def index():
    return {
        'msg': 'Home page',
        'status': status.HTTP_200_OK
    }
    
    
@app.post('/test')
async def test(request: Request):
    data = await request.json()
    
    username = data.get('username')
    password = data.get('password')
    
    
    return {
        'username': username,
        'password': password,
        'status': status.HTTP_200_OK
    }
    
    
@app.get('/test1/{id}')
def index(id:int):
    return {
        'msg': id,
        'status': status.HTTP_200_OK
    }
    
    
