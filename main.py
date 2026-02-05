from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import FastAPI , Request      #Depends is used for dependency injection it takes the function in it and injects it in the current route 
from database import engine
from models import Base

from routers import auth , todos , admin , users 

app = FastAPI()
Base.metadata.create_all(engine)

templates = Jinja2Templates(directory = "templates")
app.mount("/static", StaticFiles(directory = "static") , name ="static")

@app.get("/")
def test(request:Request):
    return templates.TemplateResponse("home.html" , {"request": request})

@app.get("/healthy")
def health():
    return {"status": "health is wealth!!!!"}


app.include_router(auth.router)
app.include_router(todos.route)
app.include_router(admin.router)
app.include_router(users.router)
