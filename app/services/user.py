from app.schemas.user import UserCreate
from app.models.users import User
from sqlalchemy.orm import Session
from app.core.security import hash_password,verify_password,create_access_token



def create_user(db: Session, user_in: UserCreate) -> User:
    if db.query(User).filter(User.email == user_in.email).first():
        raise ValueError("User already exists")
    
    user = User(
        email=user_in.email,
        hashed_password= hash_password(user_in.password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
    
def authenticate_user(db: Session, email: str, password: str) -> str:
    
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise ValueError("Incorrect email or password")

    if not verify_password(password,user.hashed_password):
        raise ValueError("Incorrect email or password")
    return create_access_token({"sub":str(user.id)})
    
     
