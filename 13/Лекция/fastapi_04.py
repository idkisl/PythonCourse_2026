# Аргументы в пути
# Проверка: /say_hello/Ivan, /info/abc/3, /info/abc/x
from fastapi import FastAPI, Path

app = FastAPI()

@app.get('/say_hello/{name}')
def say_hello(name):
    return f'Hello, {name}!'

@app.get('/info/{name}/{number}')
def info(name, number: int = Path(ge=0, le=100)):
    return name * number

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
