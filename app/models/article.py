from sqlalchemy import Column, Integer, String, Float
from .base import Base
class Article(Base):
    __tablename__="articles"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    author=Column(String,nullable=False)