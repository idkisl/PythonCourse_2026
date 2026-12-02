from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


class Book(BaseModel):
    title: str
    pages: int = Field(gt=0)


class BookPatch(BaseModel):
    title: str | None = None
    pages: int | None = Field(default=None, gt=0)


books = {
    1: Book(title='Метель', pages=30)
}


@app.get('/books/1')
def read():
    return books[1]


@app.patch('/books/{book_id}')
def update(book_id: int, patch: BookPatch):
    if book_id not in books:
        raise HTTPException(404, 'Книга не найдена')

    changes = patch.model_dump(exclude_unset=True)
    old_book = books[book_id].model_dump()
    for key in changes:
        if changes[key] is None:
            raise HTTPException(422, 'Некорректное значение')
        old_book[key] = changes[key]

    books[book_id] = Book(**old_book)

    return books[book_id]


if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, port=8080)