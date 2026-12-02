# Страницы сайта
# Проверка: /, /index, /about, /help
from fastapi import FastAPI

app = FastAPI()

@app.get('/')
@app.get('/index')
def index():
    return 'Главная страница'

@app.get('/about')
def about():
    return 'О сайте'

@app.get('/help')
def help_page():
    return 'Помощь'

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
