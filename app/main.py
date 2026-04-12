from fastapi import FastAPI
from model.records import Record
from model.user import User
from database import Base , engine
from router.auth import router

app = FastAPI()
app.include_router(router)

Base.metadata.create_all(engine)