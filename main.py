from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def index():
    return {"message": "Hello, World!"}

@app.get("/about")
def about():
    return {"message": "This is the about page."}

# class Item(BaseModel):
#     name: str
#     price: float
#     description: str | None = None

# @app.post("/items/")
# def create_item(item: Item):
#     return item