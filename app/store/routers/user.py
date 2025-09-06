from fastapi import Depends, status, HTTPException, APIRouter
from store import schemas, models
from sqlalchemy.orm import Session
from store.Hashing import Hashing
from store.database import get_db
from store.services.user import UserService

hashing = Hashing()
user_service = UserService()
router = APIRouter(
    prefix="/Users",
    tags=["Users"]
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_user(request: schemas.User, db: Session = Depends(get_db)):
    user = user_service.create_user(request, db)
    return user

@router.get("/{user_id}", status_code=status.HTTP_200_OK, response_model=schemas.ShowUser)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = user_service.get_user_by_id(user_id, db)
    if user is None:
        raise HTTPException(status_code=404, detail=f"User with id {user_id} not found")
    return user