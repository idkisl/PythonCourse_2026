# Обработка ошибок
# Проверка: /missing, /unknown
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.exception_handlers import http_exception_handler

app = FastAPI()

@app.get('/')
def index():
    return {'message': 'Главная страница'}

@app.get('/missing')
def missing():
    raise HTTPException(status_code=404, detail='Страница не найдена')

@app.exception_handler(StarletteHTTPException)
async def handle_error(request, exc):
    if exc.status_code == 404:
        return HTMLResponse('<h1>404 — Страница не найдена</h1><a href="/">Домой</a>', status_code=404)
    return await http_exception_handler(request, exc)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
