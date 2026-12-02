# Форматы ответа сервера: JSON, обычный текст, HTML
# Проверка: /, /text, /html
from fastapi import FastAPI
from fastapi.responses import PlainTextResponse, HTMLResponse

app = FastAPI()

# JSON: браузер получает строку в кавычках.
@app.get('/')
def index():
    return 'Hello, World!'

# Обычный текст: без кавычек.
@app.get('/text', response_class=PlainTextResponse)
def text():
    return 'Hello, World!'

# HTML: браузер отображает заголовок, а не HTML-код.
@app.get('/html', response_class=HTMLResponse)
def html():
    return '<h1>Hello, World!</h1>'

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=8080)
