from pydantic import BaseModel

class ArticleReq(BaseModel):
    title:str
    author:str