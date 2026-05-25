from pydantic import BaseModel 

class contentCreate(BaseModel):
    title:str 
    record:str 

class contentUpdate(BaseModel):
    title:str 
    record:str 
    