from fastapi.security import OAuth2PasswordRequestForm
from fastapi import APIRouter, Depends , HTTPException
from model.user import User
from schema.user import UserResponse , UserRegister
from utils.hashing import hash_password , verify_password
from utils.jwt import create_access_token , verify_access_token
from sqlalchemy.orm import Session 
from database import get_db

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register", response_model=UserResponse)
def register_user(user : UserRegister ,db:Session = Depends(get_db)):
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400 , detail="User already exist")
    hashed_password = hash_password(user.password)
    new_user = User(
        email = user.email,
        first_name = user.first_name,
        last_name = user.last_name,
        hashed_password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/login")
def login_user(db:Session = Depends(get_db) , form:OAuth2PasswordRequestForm = Depends()):
    user = db.query(User).filter(User.email == form.username).first()
    if not user :
        raise HTTPException(status_code=404 , detail="user not found")
    password_verfication = verify_password(form.password , user.hashed_password)
    if not password_verfication:
        raise HTTPException(status_code=401 , detail="wrong password")
    token = create_access_token({"sub":str(user.id), "role": user.role.value})
    return {"access_token":token , "token_type": "bearer"}
    
       
