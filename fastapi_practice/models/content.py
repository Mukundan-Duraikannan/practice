from sqlalchemy import Column,String,Integer,ForeignKey
from database import Base 
class Content(Base):
    __tablename__="notes"

    id=Column(Integer,primary_key=True,index=True)
    title=Column(String)
    record=Column(String)

    user_id=Column(Integer,ForeignKey("users.id"))