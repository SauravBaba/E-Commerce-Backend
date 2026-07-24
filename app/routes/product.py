from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.core.security import get_current_admin_user
from app.core.database import get_db
from fastapi import Depends
from fastapi import APIRouter
from app.schemas.product import ProductCreate,ProductOut
from app.services.product import create_product,delete_product,get_product,get_products,update_product


router = APIRouter(
    prefix="/products", 
    tags=["products"]
)


@router.get("/",response_model=list[ProductOut],status_code=status.HTTP_200_OK)
def get_all_products(db:Session=Depends(get_db)):   
    try:
        return get_products(db)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(e))


@router.get("/{product_id}",response_model=ProductOut,status_code=status.HTTP_200_OK)
def get_product_by_id(product_id:int,db:Session=Depends(get_db)):
    try:
        return get_product(db,product_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(e))


@router.post("/",response_model=ProductOut,status_code=status.HTTP_201_CREATED,dependencies=[Depends(get_current_admin_user)])
def create_new_product(product:ProductCreate,db:Session=Depends(get_db)):
    try:
        return create_product(db,product)
    except ValueError as e:
        if str(e) == "Category not found":
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))



@router.put("/{product_id}",response_model=ProductOut,status_code=status.HTTP_200_OK,dependencies=[Depends(get_current_admin_user)])
def update_product_by_id(product_id:int,product:ProductCreate,db:Session=Depends(get_db)):
    try:
        return update_product(db,product_id,product)    
    except ValueError as e:
        if str(e) == "Category not found":
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))



@router.delete("/{product_id}",status_code=status.HTTP_204_NO_CONTENT,dependencies=[Depends(get_current_admin_user)])
def delete_product_by_id(product_id:int,db:Session=Depends(get_db)):
    try:
        return delete_product(db,product_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(e))