from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from schemas.user import UserLogin
from database import get_db
from auth import verify_password,create_access_token,create_refresh_token
from models.user import User 
router=APIRouter(tags=["Authentication"])

@router.post("/login")
def login(user:UserLogin,db:Session=Depends(get_db)):
    existing=db.query(User).filter(User.username==user.username).first()
    if not existing:
        raise HTTPException(status_code=404,detail="Not found")
    if not verify_password(user.password,existing.password):
        raise HTTPException(status_code=401,detail="Invalid pwd")
    access_token=create_access_token({"id":existing.id,"role":existing.role})
    refresh_token=create_refresh_token({"id":existing.id})

    return {
        "access_token":access_token,
        "refresh_token":refresh_token,
        "token_type":"bearer"
    }