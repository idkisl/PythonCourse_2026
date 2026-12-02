# Шаблоны Jinja2
# Проверка: /nice_page/Ivan
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory='templates')

@app.get('/nice_page/{name}', response_class=HTMLResponse)
def nice_page(request: Request, name):
    return templates.TemplateResponse(request=request, name='hello.html', context={'name': name, 'date': '01.12.2026'})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
