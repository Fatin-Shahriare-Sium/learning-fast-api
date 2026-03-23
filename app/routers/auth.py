from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from app.oauth2 import create_access_token
from ..database import get_db
from ..schemas.auth_schema import LoginReq
from ..models import *
from pwdlib import PasswordHash
ph = PasswordHash.recommended()
from fastapi.security import OAuth2PasswordRequestForm
router=APIRouter()

@router.post("/login")
def login(user_credentials : OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    targeted_user=db.query(User).filter(User.email==user_credentials.username).first()
    
    # ❌ user not found
    if not targeted_user:
        raise HTTPException(status_code=404, detail="User not found")

    # ❌ wrong password (assuming plain text for now)
    if ph.verify(user_credentials.password, targeted_user.password) == False:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # ✅ success
    access_token = create_access_token(data={"id": targeted_user.id, "email": targeted_user.email})
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }