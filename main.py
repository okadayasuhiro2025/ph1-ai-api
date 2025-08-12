# main.py
from fastapi import FastAPI
from routers import test   #routesに追加したファイルを指定

app = FastAPI()

app.include_router(test.router)

