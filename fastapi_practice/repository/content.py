from sqlalchemy.orm import Session
from fastapi import Depends
from models.content import Content
from database import get_db
def create_Content(data,db:Session,current_user):
    new_data=Content(title=data.title,record=data.record,user_id=current_user.id)

    db.add(new_data)
    db.commit()
    db.refresh(new_data)

    return new_data

def getContent(db:Session,current_user):
    if current_user.role=="admin":
        return db.query(Content).all()
    return db.query(Content).filter(Content.user_id==current_user.id).first()

def getContentById(id:int,db:Session,current_user):
    post=db.query(Content).filter(Content.id==id).first()
    if not post:
        return None
    if current_user.role!="admin" and post.user_id!=current_user.id:
        return None
    return post

def update_Content(id:int,data,db:Session,current_user):
    existing=db.query(Content).filter(Content.id==id).first()
    if existing is None:
        return None 
    if current_user.role!="admin" and existing.user_id!=current_user.id:
        return None
    existing.title=data.title
    existing.record=data.record
    db.add(existing)
    db.commit()
    db.refresh(existing)
    return existing

def deleteContent(id:int,db:Session,current_user):
    deletecontent=db.query(Content).filter(Content.id==id).first()
    if deletecontent is None:
        return None 
    if current_user.role!="admin" and deletecontent.user_id!=current_user.id:
        return None
    db.delete(deletecontent)
    db.commit()
    return "Deleted"