# Полный CRUD; POST повторно с тем же id -> 409.
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import uvicorn

app = FastAPI()


class Book(BaseModel):
    title: str
    pages: int = Field(gt=0)


class BookPatch(BaseModel):
    title: str | None = None
    pages: int | None = Field(default=None, gt=0)


books = {
    1: Book(title='Метель', pages=30),
    2: Book(title='Дубровский', pages=150)
}


# READ — получение всех книг
@app.get('/books')
def get_books():
    return books


# READ — получение одной книги
@app.get('/books/{book_id}')
def get_book(book_id: int):
    if book_id not in books:
        raise HTTPException(404, 'Книга не найдена')
    return books[book_id]


# CREATE — добавление книги
@app.post('/books', status_code=201)
def create_book(book: Book):
    book_id = max(books, default=0) + 1
    books[book_id] = book
    return {'id': book_id, 'book': book}


# UPDATE — полная замена книги
@app.put('/books/{book_id}')
def replace_book(book_id: int, book: Book):
    if book_id not in books:
        raise HTTPException(404, 'Книга не найдена')
    books[book_id] = book
    return book


# UPDATE — частичное изменение книги
@app.patch('/books/{book_id}')
def update_book(book_id: int, patch: BookPatch):
    if book_id not in books:
        raise HTTPException(404, 'Книга не найдена')
    book = books[book_id]
    if patch.title is not None:
        book.title = patch.title
    if patch.pages is not None:
        book.pages = patch.pages
    return book


# DELETE — удаление книги
@app.delete('/books/{book_id}', status_code=204)
def delete_book(book_id: int):
    if book_id not in books:
        raise HTTPException(404, 'Книга не найдена')
    del books[book_id]


if __name__ == '__main__':
    uvicorn.run(app, port=8080, host='127.0.0.1')