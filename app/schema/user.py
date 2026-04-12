from pydantic import BaseModel, ConfigDict


class UserRegister(BaseModel):
    email :str
    first_name :str
    last_name : str
    password : str

class UserResponse(BaseModel):
    id: int
    email: str
    first_name : str
    last_name: str
    role : str
    status:str
    model_config = ConfigDict(from_attributes=True)