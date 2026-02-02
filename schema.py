from pydantic import BaseModel , Field
from typing import Optional
# odos(Base):
#     __tablename__= "Todos"

#     id = Column(Integer , primary_key = True ,index = True)
#     title = Column(String , nullable = False)
#     description = Column(String , nullable = False)
#     priority = Column(Integer)
#     complete = Column(Boolean , default = False)
class todocreate(BaseModel):
            #in int data type you cant put min_digits or max_digits as these are used for onlyt decima data types 
    title:str = Field(min_length=5)
    description:str = Field(min_length=3 , max_length = 50)
    priority:int = Field(gt=1 , lt=24)  
    complete:bool

class todoreturn(BaseModel):
    title:str   
    description:str
    priority:int   
    complete:bool
    owner_id : int

    

#Create a seperate schema for updating as it can be possible user only wants to update one feild and only one feild is fillled rest all are empty 
class updatetodo(BaseModel):
    title : Optional[str] = None
    description : Optional[str] = None
    priority : Optional[int] = None
    complete : Optional[bool] = None

class CreateUserReq(BaseModel):
    email:str
    username : str
    first_name: str
    last_name : str
    role : str
    password:str
    phone_number: str = Field(min_length = 10 , max_length = 10 , pattern = r"^[0-9]{10}$" , description = "10 digit phone number")

class Token(BaseModel):
    access_token : str
    token_type: str