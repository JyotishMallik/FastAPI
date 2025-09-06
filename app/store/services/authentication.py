from sqlalchemy.orm import Session
from store import models
from store.Hashing import Hashing
from store.services.token import TokenService

hashing = Hashing()
token_service = TokenService()

class AuthenticationService:
    def authenticate_user(self, username: str, password: str, db: Session):
        user = db.query(models.User).filter(models.User.email == username).first()
        if not user:
            return False
        if not hashing.verify_password(password, user.password):
            return False
        access_token = token_service.create_access_token(data={"sub": user.username})
        return {"access_token": access_token, "token_type": "bearer"}
    
    def verify_token(self, token: str):
        return token_service.verify_token(token)