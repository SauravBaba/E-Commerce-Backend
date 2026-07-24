from app.core.database import Base
from sqlalchemy import Column,Integer,String,func,DateTime,Numeric,ForeignKey
from sqlalchemy.orm import relationship


class Product(Base):
    __tablename__="products"
    id=Column(Integer,autoincrement=True,nullable=False,primary_key=True)
    name=Column(String,nullable=False)
    description=Column(String)
    price=Column(Numeric(10,2),nullable=False)
    stock_quantity=Column(Integer,nullable=False,default=0)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
   

    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    category = relationship("Category", back_populates="products")
