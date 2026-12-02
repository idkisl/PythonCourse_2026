from fastapi import APIRouter
router = APIRouter(prefix='/books', tags=['Книги'])

@router.get('')
def books():
    return ['Метель', 'Дубровский']
