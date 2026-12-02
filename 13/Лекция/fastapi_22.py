# PUT: полная замена ресурса (все поля обязательны).
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI()

class Book(BaseModel):
    title: str
    pages: int = Field(gt=0)

books = {1: Book(title='Метель', pages=30)}

@app.get('/books/1')
def read():
    return books[1]

@app.put('/books/{book_id}')
def replace_book(book_id: int, book: Book):
    if book_id not in books:
        raise HTTPException(404, 'Книга не найдена')
    books[book_id] = book
    return book

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
