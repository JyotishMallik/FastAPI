from sqlalchemy.orm import Session
from store import models


class ItemService:
    def create(self, item_data, db: Session):
        item = models.Item(name=item_data.name, price=item_data.price, description=item_data.description, user_id=1)
        db.add(item)
        db.commit()
        db.refresh(item)
        return item

    def get_item(self, item_id: int, db: Session):
        return db.query(models.Item).filter(models.Item.id == item_id).first()

    def get_items(self, db: Session):
        return db.query(models.Item).all()

    def update_item(self, item_id: int, item_data, db: Session):
        item = self.get_item(item_id, db)
        if item:
            for key, value in item_data.model_dump().items():
                setattr(item, key, value)
            db.commit()
            db.refresh(item)
            return item
        return None

    def delete_item(self, item_id: int, db: Session):
        item = self.get_item(item_id, db)
        if item:
            db.delete(item)
            db.commit()
            return True
        return False