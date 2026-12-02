# Работа с запросами
# Проверка: /search?q=python&tag=web&tag=fastapi
from fastapi import FastAPI, Request, Query

app = FastAPI()

@app.get('/search')
def search(request: Request, q = '', tag: list[str] = Query(default=[])):
    return {'query': q, 'tags': tag, 'all_args': dict(request.query_params)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
