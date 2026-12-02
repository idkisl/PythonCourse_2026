# Первый сервер
# Проверка: / — JSON-строка по умолчанию
from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def index():
    return 'Hello, World!'

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
