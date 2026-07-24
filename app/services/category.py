from sqlalchemy.orm import Session
from app.models.category import Category
from app.schemas.category import CategoryCreate



def get_categories(db: Session) -> list[Category]:
    return db.query(Category).all()


def get_category(db: Session, category_id: int) -> Category:
    category=db.query(Category).filter(Category.id == category_id).first()
    if category is None:
        raise ValueError("Category not found")
    return category



def create_category(db: Session, category_in: CategoryCreate) -> Category:
    category = Category(**category_in.model_dump())
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


def update_category(db: Session, category_id: int, category_in: CategoryCreate) -> Category:
    category=db.query(Category).filter(Category.id == category_id).first()
    if category is None:
        raise ValueError("Category not found")
    for key, value in category_in.model_dump().items():
        setattr(category, key, value)
    db.commit()
    db.refresh(category)
    return category



def delete_category(db: Session, category_id: int) -> None:
    category=db.query(Category).filter(Category.id == category_id).first()
    if category is None:
        raise ValueError("Category not found")
    db.delete(category)
    db.commit()
    return None

