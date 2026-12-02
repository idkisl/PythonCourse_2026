# Статический контент
# Проверка: /, /static/img/logo.svg
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount('/static', StaticFiles(directory='static'), name='static')

@app.get('/', response_class=HTMLResponse)
def index():
    return '<h1>Мой сайт</h1><img src="/static/img/logo.svg" alt="Логотип" width="240">'

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
