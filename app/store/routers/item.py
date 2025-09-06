from fastapi import Depends, status, Response, HTTPException, APIRouter
from store import schemas, models
from sqlalchemy.orm import Session
from typing import List
from store.Hashing import Hashing
from store.database import get_db
from store.services.item import ItemService
from store.services import oauth2 

hashing = Hashing()
item_service = ItemService()
router = APIRouter(
    prefix="/Items",
    tags=["Items"]
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_item(request: schemas.Item, db: Session = Depends(get_db), get_current_user: int = Depends(oauth2.get_current_user)):
    item = item_service.create(request, db)
    return item

@router.get("/{item_id}", status_code=status.HTTP_200_OK, response_model = schemas.ShowItem)
def read_item(item_id: int, db: Session = Depends(get_db), get_current_user: int = Depends(oauth2.get_current_user)):
    item = item_service.get_item(item_id, db)
    if item is None:
        raise HTTPException(status_code=404, detail=f"Item with id {item_id} not found")
    return item

@router.get("/", status_code=status.HTTP_200_OK, response_model=List[schemas.ShowItem])
def read_items(db: Session = Depends(get_db), get_current_user: int = Depends(oauth2.get_current_user)):
    items = item_service.get_items(db)
    return items

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, db: Session = Depends(get_db), get_current_user: int = Depends(oauth2.get_current_user)):
    item = item_service.delete_item(item_id, db)
    if item is None:
        raise HTTPException(status_code=404, detail=f"Item with id {item_id} not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{item_id}", status_code=status.HTTP_202_ACCEPTED)
def update_item(item_id: int, request: schemas.Item, db: Session = Depends(get_db), get_current_user: int = Depends(oauth2.get_current_user)):
    item = item_service.update_item(item_id, request, db)
    if item is None:
        raise HTTPException(status_code=404, detail=f"Item with id {item_id} not found")
    item.name = request.name
    item.price = request.price
    item.description = request.description
    db.commit()
    db.refresh(item)
    return item