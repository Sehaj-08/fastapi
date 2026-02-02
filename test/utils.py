from ..models import Todos
import pytest
from fastapi.testclient import TestClient
from ..main import app 
from sqlalchemy.orm import sessionmaker
from ..database import Base
from sqlalchemy.pool import StaticPool
from sqlalchemy import create_engine, text


SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"       #for testing we dont use profuction database we create sepereate database for testing 
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args = {"check_same_thread":False} , poolclass = StaticPool)
TestSessionLocal = sessionmaker(autocommit = False , autoflush = False , bind = engine)

Base.metadata.create_all(bind= engine)

def overide_get_current_user():
    return {"username":"sehaj" , "user_id":3,"role":"admin"}

def getdb_override():
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture
def test_todo():
    todo = Todos(title = "hlo",description = "hlo testing" , priority = 1 , complete = False , owner_id = 3)
    db = TestSessionLocal()
    db.add(todo)
    db.commit()
    db.refresh(todo)
    yield todo
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM todos;"))
        connection.commit()

client = TestClient(app)

