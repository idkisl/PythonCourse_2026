# Pydantic без сервера: модель, значения по умолчанию, сериализация.
from pydantic import BaseModel, ValidationError

class Book(BaseModel):
    title: str
    pages: int
    available: bool = True

book = Book(title='Метель', pages='30')
print(book.pages, type(book.pages))
print(book.model_dump())
print(book.model_dump_json())
try:
    Book(title='Метель', pages='abc')
except ValidationError as error:
    print(error)
