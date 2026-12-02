# Шаблоны и управляющие конструкции
# Проверка: /nice_page/Ivan?show=true, /nice_page/Ivan?show=false
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory='templates')

@app.get('/nice_page/{name}', response_class=HTMLResponse)
def nice_page(request: Request, name, show: bool = True):
    words = ['Хорошего дня!', 'Удачи!', 'Успехов в программировании!']
    return templates.TemplateResponse(request=request, name='words.html', context={'name': name, 'show': show, 'words': words})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
