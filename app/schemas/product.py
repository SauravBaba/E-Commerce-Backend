from decimal import Decimal
from pydantic import BaseModel,ConfigDict
from app.schemas.category import CategoryOut
from datetime import datetime

class ProductBase(BaseModel):
    name: str
    description: str
    price: Decimal
    stock_quantity: int

class ProductCreate(ProductBase):
    category_id :int

class ProductOut(ProductBase):
    id: int
    created_at: datetime
    category: CategoryOut
    model_config = ConfigDict(from_attributes=True)