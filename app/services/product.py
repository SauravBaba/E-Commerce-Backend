from sqlalchemy.orm import Session
from app.models.product import Product 
from app.models.category import Category
from app.schemas.product import ProductCreate



def get_products(db: Session) -> list[Product]:
    return db.query(Product).all()


def get_product(db: Session, product_id: int) -> Product:
    product = db.query(Product).filter(Product.id == product_id).first()
    if product is None:
        raise ValueError("Product not found")
    return product
 

def create_product(db: Session, product_in: ProductCreate) -> Product:

    category=db.query(Category).filter(Category.id == product_in.category_id).first()
    if category is None:
        raise ValueError("Category not found")
    
    product = Product(**product_in.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def update_product(db: Session, product_id: int, product_in: ProductCreate) -> Product:
    product=db.query(Product).filter(Product.id == product_id).first()
    if product is None:
        raise ValueError("Product not found")   

    category=db.query(Category).filter(Category.id == product_in.category_id).first()
    if category is None:
            raise ValueError("Category not found")
    
    for key, value in product_in.model_dump().items():
        setattr(product, key, value)
    db.commit()
    db.refresh(product)
    return product


def delete_product(db: Session, product_id: int) -> None:
    product=db.query(Product).filter(Product.id == product_id).first()
    if product is None:
        raise ValueError("Product not found")
    db.delete(product)
    db.commit()
    return None

