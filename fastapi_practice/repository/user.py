from sqlalchemy.orm import Session
from models.user import User
from auth import hash_password
def createUser(user,db:Session):
    hashed_password=hash_password(user.password)
    new_user=User(username=user.username,password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

def getAll(db:Session):
    return db.query(User).all()

def getById(id:int,db:Session):
    return db.query(User).filter(User.id==id).first()

def updateUser(id:int,user,db:Session):
    exisiting=db.query(User).filter(User.id==id).first()
    if exisiting is None:
        return None 
    exisiting.username=user.username
    exisiting.password=hash_password(user.password)

    db.add(exisiting)
    db.commit()
    db.refresh(exisiting)
    return exisiting

def deleteUser(id:int,db:Session):
    deleted=db.query(User).filter(User.id==id).first()
    if deleted is None:
        return None 
    db.delete(deleted)
    db.commit()

    return "Deleted Successfully"