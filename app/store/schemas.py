from pydantic import BaseModel
class ItemBase(BaseModel):
    name: str
    price: float
    description: str | None = None

class Item(ItemBase):
    class Config:
        from_attributes = True

class User(BaseModel):
    username: str
    email: str
    full_name: str | None = None
    password: str

class ShowUserBase(BaseModel):
    full_name: str
    email: str


class ShowUser(ShowUserBase):
    purchased_items: list[Item] = []
    class Config:
        from_attributes = True

class ShowItem(BaseModel):
    name: str
    buyer: ShowUserBase
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: str | None = None