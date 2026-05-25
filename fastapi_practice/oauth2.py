from fastapi.security import OAuth2PasswordBearer
from auth import verify_token
from sqlalchemy.orm import Session
from fastapi import Depends,HTTPException
from jose import JWTError
from database import get_db
from models.user import User
oauth2_scheme=OAuth2PasswordBearer(tokenUrl="login")

def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db)):
    credentials_exception=HTTPException(status_code=401,detail="Invalid token")
    try:
        payload=verify_token(token)
        user_id=payload.get("id")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user=db.query(User).filter(User.id==user_id).first()

    if user is None:
        raise credentials_exception
    return user

def admin_only(current_user:User=Depends(get_current_user)):
    if current_user.role!="admin":
        raise HTTPException(status_code=403,detail="Admin only")
    return current_user