from fastapi import APIRouter, status


router = APIRouter()



@router.get('/regis')
def regis():
    
    return {
        'msg': 'regis',
        'status': status.HTTP_200_OK
    }
    
@router.get('/detail')
def login():
    return {
        'msg': 'login',
        'status': status.HTTP_200_OK
    }