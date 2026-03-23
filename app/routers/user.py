from fastapi import FastAPI,Depends,HTTPException,APIRouter
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.user_schema import UserCreateReq
from ..models import *
from pwdlib import PasswordHash
password_hash = PasswordHash.recommended()
router=APIRouter()
@router.post("/user/create")
def user_create(user:UserCreateReq,db:Session=Depends(get_db)):
    hashed_password = password_hash.hash(user.password)
    new_user=User(
        name=user.name,
        email=user.email,
        password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return{
        "success":True
    }