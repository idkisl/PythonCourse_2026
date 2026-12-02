from fastapi import APIRouter
router = APIRouter(tags=['Состояние'])

@router.get('/ping')
def ping():
    return {'status': 'ok'}
