from fastapi import FastAPI
from database import Base,engine
from fastapi.middleware.cors import CORSMiddleware
from routers.user import router as user_router
from routers.content import router as content_router
from routers.auth import router as auth_router
app=FastAPI()

Base.metadata.create_all(bind=engine)
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_headers=["*"],allow_methods=["*"],allow_credentials=True)
app.include_router(user_router)
app.include_router(content_router)
app.include_router(auth_router)