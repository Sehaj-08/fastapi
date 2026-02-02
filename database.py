from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
SQL_DATABASE_URL = "postgresql://postgres:25623456@localhost:5432/TodoApplicationDatabase"
engine = create_engine(SQL_DATABASE_URL)
Sessionlocal = sessionmaker(autocommit = False,autoflush=False ,bind = engine)
Base =  declarative_base()



# SQL_DATABASE_URL = "sqlite:///./todosapp.db"
# connect_args = {"check_same_thread" : False}

# if wann again connect to sqlite use the above link but data will be vanished and you will have to store from the beg