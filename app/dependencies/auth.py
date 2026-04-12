from fastapi.security import OAuth2PasswordBearer 
from model.user import User
from sqlalchemy.orm import Session
from utils.jwt import verify_access_token
from database import get_db
from fastapi import Depends,HTTPException

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token : str = Depends(oauth2_scheme), db: Session=Depends(get_db)):
    payload = verify_access_token(token)
    user_id = payload.get("sub")
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user


