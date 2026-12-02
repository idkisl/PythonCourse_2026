# POST: JSON в теле запроса. Проверять в /docs.
from fastapi import FastAPI
from pydantic import BaseModel, Field
app = FastAPI()

class Book(BaseModel):
    title: str
    pages: int = Field(gt=0)

@app.post('/books', status_code=201)
def create_book(book: Book):
    return book

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
