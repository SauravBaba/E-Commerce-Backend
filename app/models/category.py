from app.core.database import Base
from sqlalchemy import Column,Integer,String,func,DateTime
from sqlalchemy.orm import relationship

class Category(Base):
    __tablename__="categories"
    id=Column(Integer,autoincrement=True,nullable=False,primary_key=True)
    name=Column(String,unique=True,nullable=False)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
    
    products = relationship("Product", back_populates="category")