# API: JSON, health check, Swagger. GET /books, /ping.
# После запуска перейди на страницу /docs, /redoc
from fastapi import FastAPI
app = FastAPI()

@app.get('/ping')
def ping():
    return {'status': 'ok'}

@app.get('/books')
def books():
    print('Получен запрос')
    return [{'id': 1, 'title': 'Капитанская дочка'}]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
