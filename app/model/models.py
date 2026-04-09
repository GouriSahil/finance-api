from sqlalchemy import Integer , String, DateTime, ForeignKey , Text
from sqlalchemy.orm import Mapped , MappedColumn , relationship
from database import Base

class User(Base):
    __tablename__ = "users"
    pass
