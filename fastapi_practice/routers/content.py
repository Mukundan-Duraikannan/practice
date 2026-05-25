from fastapi import APIRouter,HTTPException,Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.content import contentCreate,contentUpdate
from repository.content import create_Content,getContent,getContentById,update_Content,deleteContent
from oauth2 import get_current_user
router=APIRouter(prefix="/records",tags=["Content"])

@router.post("/")
def add_data(data:contentUpdate,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    return create_Content(data,db,current_user)

@router.get("/")
def get_data(db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    return getContent(db,current_user)

@router.get("/{id}")
def get_dataById(id:int,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    post=getContentById(id,db,current_user)
    if post is None:
        raise HTTPException(status_code=404,detail="Not found")
    return post

@router.put("/{id}")
def update_data(id:int,data:contentCreate,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    updated_content=update_Content(id,data,db,current_user)
    if updated_content is None:
        raise HTTPException(status_code=404,detail="Not found")
    return updated_content

@router.delete("/{id}")
def delete_data(id:int,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    delete_content=deleteContent(id,db,current_user)
    if delete_content is None:
        raise HTTPException(status_code=404,detail="Not found")
    return delete_content
