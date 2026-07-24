from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.services.user import create_user,authenticate_user
from fastapi import APIRouter,Response
from app.schemas.user import UserCreate,UserOut,UserLogin
from app.core.database import get_db
from fastapi import Depends


router = APIRouter(
    prefix="/auth", 
    tags=["auth"]
)

@router.post("/signup",response_model=UserOut, status_code=status.HTTP_201_CREATED)
def signup(user:UserCreate,db:Session=Depends(get_db)):
    try:
        return create_user(db,user)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=str(e))
    
@router.post("/login",status_code=status.HTTP_200_OK)
def login(user:UserLogin,db:Session=Depends(get_db)):
    try:
        token = authenticate_user(db,user.email,user.password)
        return {"access_token":token,"token_type":"bearer"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=str(e))
    
    

