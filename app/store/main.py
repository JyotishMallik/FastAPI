from fastapi import FastAPI
from store.database import engine
from store import models

app = FastAPI()
models.Base.metadata.create_all(bind=engine)

routers = [ "store.routers.user", "store.routers.item", "store.routers.authentication"]
for router in routers:
    module = __import__(router, fromlist=["router"])
    app.include_router(module.router)