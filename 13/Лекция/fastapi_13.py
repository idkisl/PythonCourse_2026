# Bootstrap
# Проверка: /
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory='templates')

@app.get('/', response_class=HTMLResponse)
def index(request: Request):
    students = ['Иванов', 'Петров', 'Сидоров']
    return templates.TemplateResponse(request=request, name='bootstrap.html', context={'students': students})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
