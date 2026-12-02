# Перенаправление страниц
# Проверка: /old
from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse, PlainTextResponse

app = FastAPI()

@app.get('/old')
def old_page(request: Request):
    return RedirectResponse(request.url_for('new_page'), status_code=307)

@app.get('/new', response_class=PlainTextResponse)
def new_page():
    return 'Новая страница'

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
