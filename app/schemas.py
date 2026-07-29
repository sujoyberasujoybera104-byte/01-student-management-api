"""Define the Pydantic schemas for dataValidate request 
and response data and serialization.It is not responsible 
for talking to the database. it's like a the menu in restrurent"""

from pydantic import BaseModel, Field, ConfigDict
class StudentCreate(BaseModel):
    student_id : int
    name : str = Field(min_length = 1)
    age : int = Field(gt = 0, lt = 120)
    branch : str = Field(min_length = 1)
    

class StudentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    student_id: int
    name: str
    age: int
    branch: str

class StudentUpdate(BaseModel):
    name: str = Field(min_length = 1)
    age : int = Field(gt = 0, lt = 120)
    branch: str = Field(min_length = 1)

class UserCreate(BaseModel):
    username: str = Field(min_length=3)
    password: str = Field(min_length=6)


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str