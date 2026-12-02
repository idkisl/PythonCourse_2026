# Depends: FastAPI вызывает функцию поиска перед выполнением.
from fastapi import FastAPI, Depends, HTTPException
app = FastAPI()
books = {1: {'id': 1, 'title': 'Метель'}}

def find_book(book_id: int):
    if book_id not in books:
        raise HTTPException(404, 'Книга не найдена')
    return books[book_id]

@app.get('/books/{book_id}')
def read(book = Depends(find_book)):
    return book

@app.delete('/books/{book_id}')
def delete(book = Depends(find_book)):
    del books[book['id']]
    return {'deleted': book['id']}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
