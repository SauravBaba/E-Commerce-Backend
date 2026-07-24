from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.core.security import get_current_admin_user
from app.services.category import create_category,delete_category,get_category,get_categories,update_category
from fastapi import APIRouter
from app.schemas.category import CategoryCreate,CategoryOut
from app.core.database import get_db
from fastapi import Depends


router = APIRouter(
    prefix="/categories", 
    tags=["categories"]
)


@router.get("/",response_model=list[CategoryOut],status_code=status.HTTP_200_OK)
def get_all_categories(db:Session=Depends(get_db)):
    try:
        return get_categories(db)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(e))

@router.get("/{category_id}",response_model=CategoryOut,status_code=status.HTTP_200_OK)
def get_category_by_id(category_id:int,db:Session=Depends(get_db)):
    try:
        return get_category(db,category_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(e))


@router.post("/",response_model=CategoryOut,status_code=status.HTTP_201_CREATED,dependencies=[Depends(get_current_admin_user)])
def create_new_category(category:CategoryCreate,db:Session=Depends(get_db)):
    try:
        return create_category(db,category)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(e))


@router.put("/{category_id}",response_model=CategoryOut,status_code=status.HTTP_200_OK,dependencies=[Depends(get_current_admin_user)])
def update_category_by_id(category_id:int,category:CategoryCreate,db:Session=Depends(get_db)):
    try:
        return update_category(db,category_id,category)
    except ValueError as e:     
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(e))


@router.delete("/{category_id}",status_code=status.HTTP_204_NO_CONTENT,dependencies=[Depends(get_current_admin_user)])
def delete_category_by_id(category_id:int,db:Session=Depends(get_db)):
    try:
        return delete_category(db,category_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(e))