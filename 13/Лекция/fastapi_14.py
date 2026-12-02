# Формы GET и POST
# Проверка: /form
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory='templates')

@app.get('/form', response_class=HTMLResponse)
def form(request: Request):
    return templates.TemplateResponse(request=request, name='form.html', context={})

@app.post('/form', response_class=HTMLResponse)
def submit(request: Request, name: str = Form(), email: str = Form()):
    return templates.TemplateResponse(request=request, name='success.html', context={'name': name, 'email': email})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
