# response_model: наружу только публичные поля.
from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class BookPublic(BaseModel):
    id: int
    title: str

@app.get('/books/1', response_model=BookPublic)
def read():
    return {'id': 1, 'title': 'Метель', 'internal_note': 'Служебное поле'}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
