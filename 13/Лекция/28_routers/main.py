from fastapi import FastAPI
from api.books import router
from api.ping import router as ping_router
app = FastAPI()
app.include_router(router)
app.include_router(ping_router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
