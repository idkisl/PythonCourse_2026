# Собственный CSS и итоговый сайт
# Проверка: /
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory='templates')
app.mount('/static', StaticFiles(directory='static'), name='static')

# Учебное хранилище: очищается при перезапуске.
participants = []

@app.get('/', response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse(request=request, name='final.html', context={'participants': participants})

@app.post('/register')
def register(name: str = Form(min_length=1, max_length=80)):
    if name.strip():
        participants.append(name.strip())
    return RedirectResponse('/', status_code=303)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
