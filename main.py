from fastapi import FastAPI        #Depends is used for dependency injection it takes the function in it and injects it in the current route 
from database import engine
from models import Base

from routers import auth , todos , admin , users 

app = FastAPI()
Base.metadata.create_all(engine)
@app.get("/healthy")
def health():
    return {"status": "health is wealth!!!!"}


app.include_router(auth.router)
app.include_router(todos.route)
app.include_router(admin.router)
app.include_router(users.router)
