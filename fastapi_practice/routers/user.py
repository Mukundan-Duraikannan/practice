from fastapi import APIRouter,HTTPException,Depends
from database import get_db
from sqlalchemy.orm import Session
from schemas.user import UserCreate,UserUpdate
from repository.user import createUser,getAll,getById,updateUser,deleteUser
from oauth2 import admin_only
router=APIRouter(prefix='/user',tags=["Users"])

@router.post("/")
def create_user(user:UserCreate,db:Session=Depends(get_db)):
    return createUser(user,db)

@router.get("/")
def get_all(db:Session=Depends(get_db),admin=Depends(admin_only)):
    return getAll(db)

@router.get("/{id}")
def get_byId(id:int,db:Session=Depends(get_db),admin=Depends(admin_only)):
    return getById(id,db)

@router.put("/{id}")
def update_user(id:int,user:UserUpdate,db:Session=Depends(get_db),admin=Depends(admin_only)):
    updatedUser=updateUser(id,user,db)
    if updatedUser is None:
        raise HTTPException(status_code=404,detail="Not found")
    return updatedUser

@router.delete("/{id}")
def delete_user(id:int,db:Session=Depends(get_db),admin=Depends(admin_only)):
    deletedUser=deleteUser(id,db)
    if deletedUser is None:
        raise HTTPException(status_code=404,detail="Not found")
    return deletedUser