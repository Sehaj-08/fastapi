from fastapi import APIRouter , Depends ,HTTPException , Path,Query,Request       #Depends is used for dependency injection it takes the function in it and injects it in the current route 
from database import Sessionlocal 
from models import Todos
from starlette import status
from sqlalchemy.orm import Session
from schema import todocreate , updatetodo , todoreturn
from .auth import get_current_user
from typing import Annotated
from starlette.responses import RedirectResponse 
route = APIRouter(
    prefix = "/todo" ,
    tags = ["Tomorrow night i'm gonna smash you boy"]
)

#creating a dependency for checking / verifying the user then fetting his information 
user_dependency = Annotated[dict , Depends(get_current_user)]

def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()
@route.get("/get_all_tasks", status_code = status.HTTP_200_OK )
async def all_tasks( user:user_dependency,db:Session = Depends(get_db)):
    if user is None:
        raise HTTPException(status_code=404 , detail = "No user found")
    result = db.query(Todos).filter(Todos.owner_id == user.get('user_id')).all()
    if result is None:
        raise HTTPException(status_code=404 , detail = "No todo crated by the user") 
    return result



@route.post("/create_todo/" , response_model = todoreturn)
async def create_todo( new_todo:todocreate ,user:user_dependency , db:Session = Depends(get_db)):
    if user is None :
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND , detail = "Authentication failed")   #because you get the user information thought jwt decode only if token is verified as first user input username , password -- the password is verifies using bvrypt_context.verify -- user returned --- token is created and get_current_user func will now get the token and give back the user .. And if user is none meaning token in the request is not what was created earlier


    todo = Todos(title =new_todo.title , description = new_todo.description , priority = new_todo.priority , complete = new_todo.complete , owner_id = user.get('user_id'))
    db.add(todo)
    print(type(new_todo))
    print(type(todo))
    db.commit()
    db.refresh(todo)
    return todo


@route.delete("/delete_todo/" , status_code = status.HTTP_204_NO_CONTENT)
async def delete_id(user:user_dependency, id:int = Query(gt = 0) , db:Session = Depends(get_db)):
    if user is None:
        raise HTTPException(status_code= 404 , detail = "No such user found man shitttt!!!!!!!!!!!!!")
    result = db.query(Todos).filter(Todos.id == id).filter(Todos.owner_id == user.get('user_id')).first()
    if not result:
        raise HTTPException(status_code = 404 , detail = "No todo found man... fuck!!")
    db.delete(result)
    db.commit()


@route.get("/{todo_id}" , status_code = status.HTTP_200_OK)
async def get_todo_by_id(user:user_dependency,todo_id : int = Path(gt=0) , db:Session = Depends(get_db)):
    if user is None:
        raise HTTPException(status_code=404 , detail = "No user found")
    
    result = db.query(Todos).filter(Todos.owner_id == user.get('user_id')).filter(Todos.id == todo_id).first()
    if not result:
        raise HTTPException(status_code = 404 , detail = "No todos found man")
    return result

@route.put("/update/{id}")
async def update_todo(user :user_dependency,id:int , updated_todo:updatetodo , db:Session = Depends(get_db)):
    if user is None:
        raise HTTPException(status_code= 404 , detail = "No user found")
    result = db.query(Todos).filter(Todos.owner_id == user.get('user_id')).filter(Todos.id == id).first()    
    if not result:
        raise HTTPException(status_code=404 , detail = "No todos found")
    # result.title = updated_todo.title
    # result.description = updated_todo.description   #THE PROBLEM WITH THIS IS THAT IF USER UPDATED ONLY ONE FEILD AND LEAVES ALL OTHER EMPTY ALL THE FIELDS WILL GET UPDATED SO AND THE FEILDS WHICH WERE LEFT EMPTY BY USER WILL GET NONE IN THE DATABASE  
    # result.priority = updated_todo.priority
    # result.complete = updated_todo.complete
    
    if updated_todo.title is not None:
        result.title = updated_todo.title

    if updated_todo.description is not None:
        result.description = updated_todo.description
    
    if updated_todo.priority is not None:
        result.priority = updated_todo.priority
    
    if updated_todo.complete is not None:
        result.complete = updated_todo.complete


#    db.add(result)   No need for this cause (see the nexxt line)
# whenever an object is changes inthe table it is attached to sqlalchemy and when e change somehthing in that object it is marked dirty , 
# and when we do db.commit() all the changes in all the query objects are made inside the table itself 
#So the changes reflect automatically 
    db.commit()
    db.refresh(result)
    return result
