from sqlalchemy.orm import Session
from store import models, schemas
from store.Hashing import Hashing

hashing = Hashing()

class UserService:
    def get_user_by_id(self, user_id: int, db: Session):
        return db.query(models.User).filter(models.User.id == user_id).first()

    def get_all_users(self, db: Session):
        return db.query(models.User).all()

    def create_user(self, user: schemas.User, db: Session):
        user.password = hashing.hash_password(user.password)
        user = models.User(**user.model_dump())
        db.add(user)
        db.commit()
        db.refresh(user)
        return user