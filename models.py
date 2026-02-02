# in here we have created th table for our sqlite database file 

from database import Base 
from sqlalchemy import Column , Integer , String , Boolean , ForeignKey

class Users(Base):
    __tablename__ = "users"

    id = Column(Integer , primary_key = True , index = True)
    email = Column(String , unique= True , nullable = False)
    username = Column(String , unique = True , nullable= False)
    first_name = Column(String)
    last_name = Column(String)
    hashed_password = Column(String)
    is_active  = Column(Boolean,default = True)
    role = Column(String)
    phone_number = Column(String , unique = True)


class Todos(Base):
    __tablename__= "todos"

    id = Column(Integer , primary_key = True ,index = True)
    title = Column(String , nullable = False)
    description = Column(String , nullable = False)
    priority = Column(Integer)
    complete = Column(Boolean , default = False)
    owner_id = Column(Integer , ForeignKey("users.id"))