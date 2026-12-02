# Параметры запроса
# Проверка: /say_hello?name=Ivan
from fastapi import FastAPI

app = FastAPI()

@app.get('/say_hello')
def say_hello(name = 'Гость'):
    # Вместо input(): данные приходят из адресной строки браузера.
    return f'Hello, {name}!'

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
