from pydantic import BaseModel

class UserCreateReq(BaseModel):
    name:str
    email:str
    password:str