from fastapi import APIRouter , Depends ,HTTPException , Path,Query       #Depends is used for dependency injection it takes the function in it and injects it in the current route 
from database import Sessionlocal 
from models import Todos ,Users
from starlette import status
from sqlalchemy.orm import Session
from schema import todocreate , updatetodo , todoreturn
from .auth import get_current_user
from typing import Annotated
router = APIRouter(
    prefix = "/admin" ,
    tags = ["I wann fght with your chicken"]
)

#creating a dependency for checking / verifying the user then fetting his information 
user_dependency = Annotated[dict , Depends(get_current_user)]

def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/get_all_todos")
async def get_all_todos(user:user_dependency, db:Session = Depends(get_db) ):
    if user is None or user.get('role') != "admin":
        raise HTTPException(status_code=404 , detail="Authentication sssdenied")
    return db.query(Todos).all()

@router.delete("/delete_todo/{todo_id}")
async def delete_todo(user:user_dependency , todo_id : int , db:Session = Depends(get_db)):
    if user is None or user.get('role') != "admin":
        raise HTTPException(status_code = 40 , detail="Authentication denied man fuck you!!!!")
    result = db.query(Todos).filter(Todos.id == todo_id).first()
    if result is None:
        raise HTTPException(status_code=404 , detail = "No todo found")
    db.delete(result)
    db.commit()


    #the imporvement i have to do is user cant entr his role cause all users can add admin then 
@router.delete("/delete_user")
async def delete(user:user_dependency , id:int , db:Session = Depends(get_db)):
    if not user or user.get("role") != "admin":
        raise HTTPException(status_code=404 ,detail = "Authentication failed")
    result = db.query(Users).filter(Users.id == id).first()
    if not result:
        raise HTTPException(status_code = 404 , detail = f"NO user with user if {id} found")
    db.delete(result)
    db.commit()
    return {"User deleted successfully"}