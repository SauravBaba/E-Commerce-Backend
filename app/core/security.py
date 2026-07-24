from passlib.context import CryptContext
from jose import jwt,JWTError
from app.core.config import settings
from datetime import datetime, timedelta, timezone
from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.core.database import get_db
from app.models.users import User

security_scheme = HTTPBearer()

# bcrypt only accepts passwords up to 72 bytes. bcrypt_sha256 pre-hashes the
# password before applying bcrypt, so new passwords are not silently truncated.
# Keep bcrypt here to continue verifying hashes created before this change.
pwd_context = CryptContext(
    schemes=["bcrypt_sha256", "bcrypt"],
    deprecated="auto",
)


def hash_password(password:str)->str:
    return pwd_context.hash(password)


def verify_password(plain_pasword:str,hashed_password:str)->bool:
    return pwd_context.verify(plain_pasword,hashed_password)


def create_access_token(data:dict)->str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    return jwt.encode(to_encode,settings.SECRET_KEY,algorithm=settings.ALGORITHM)
    

def decode_access_token(token:str)->dict | None:
    try:
        return jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
    except JWTError:
        return None


    
    
def get_current_user(token: HTTPAuthorizationCredentials = Depends(security_scheme),db: Session = Depends(get_db)) -> User:

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )


    payload = decode_access_token(token.credentials)
    if payload is None:
        raise credentials_exception

    sub = payload.get("sub")
    if sub is None:
        raise credentials_exception
    user_id = int(sub)

    if user_id is None:
        raise credentials_exception
    user =db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise credentials_exception
    return user

    
def get_current_admin_user(current_user: User = Depends(get_current_user)) -> User:
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    return current_user    