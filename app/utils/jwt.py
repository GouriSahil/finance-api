from jose import jwt , JWTError
from dotenv import load_dotenv
from datetime import timedelta , timezone , datetime
from fastapi import HTTPException
import os
load_dotenv()

SECERET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRES_MINUTES = 60

def create_access_token(data : dict):
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRES_MINUTES)
    
    jwt_data = {"sub":data.get("sub") , "role":data.get("role"), "exp":expire}
    encoded_jwt = jwt.encode(jwt_data , SECERET_KEY , algorithm=ALGORITHM)
    return encoded_jwt

def verify_access_token(token:str):
    try:
        return jwt.decode(token ,SECERET_KEY , algorithms=[ALGORITHM])
    except JWTError as error :
        raise HTTPException(status_code=401 , detail="Invalid token or expired")
