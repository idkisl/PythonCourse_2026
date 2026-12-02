# DELETE: удаление, 204 без тела, повторный запрос -> 404.
from fastapi import FastAPI, HTTPException
app = FastAPI()
books = {1: 'Метель', 2: 'Дубровский'}

@app.get('/books')
def read():
    return books

@app.delete('/books/{book_id}', status_code=204)
def delete(book_id: int):
    if book_id not in books:
        raise HTTPException(404, 'Книга не найдена')
    del books[book_id]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
