# GET: фильтрация и поиск ресурса. /books?available=true, /books/1
from fastapi import FastAPI, HTTPException
app = FastAPI()
books = {1: {'id': 1, 'title': 'Метель', 'available': True},
         2: {'id': 2, 'title': 'Дубровский', 'available': False}}

@app.get('/books')
def get_books(available: bool | None = None):
    if available is None:
        return list(books.values())
    result = []
    for book in books.values():
        if book['available'] == available:
            result.append(book)
    return result

@app.get('/books/{book_id}')
def get_book(book_id: int):
    if book_id not in books:
        raise HTTPException(404, 'Книга не найдена')
    return books[book_id]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
