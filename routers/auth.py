from starlette import status
from fastapi import APIRouter , Depends , HTTPException , Request
from schema import CreateUserReq , Token
from models import Users
from typing import Annotated
from sqlalchemy.orm import Session
from database import Sessionlocal
from datetime import timedelta , datetime , timezone
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm , OAuth2PasswordBearer
from jose import jwt , JWTError
from fastapi.templating import Jinja2Templates
router = APIRouter(
    prefix = "/auth" ,
    tags = ['God give me everything']
)
bcrypt_context = CryptContext(schemes = ['bcrypt'] , deprecated = 'auto')
oauth2 = OAuth2PasswordBearer(tokenUrl ='auth/token')     #It only tells FastAPI:token comes from Authorization: Bearer <token> Swagger docs where login endpoint is 

SECRET_KEY = "5bf1c306654923e5f34dbe70434414c2b6ae486b7384ddd57a2b495a6339468e"
ALGORITHM = "HS256"

def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()

templates = Jinja2Templates(directory = "templates")

##Pages
@router.get("/login-page")            #this means the login-page route can be accessed from suth only so type "/auth/login-page"
def login_render_page(request :Request):
    return templates.TemplateResponse("login.html" , {"request" : request})

@router.get("/register-page")            #this means the login-page route can be accessed from suth only so type "/auth/login-page"
def login_register_page(request :Request):
    return templates.TemplateResponse("register.html" , {"request" : request})

##Endpoints    
def authen(username:str , password , db):
    user = db.query(Users).filter(Users.username == username).first()
    if not user:
        raise HTTPException(status_code = 404 , detail = "no user found")
    if not bcrypt_context.verify(password , user.hashed_password):
        return False
    return user

def create_token(username : str , user_id : int , role:str, expiresdelta : timedelta):
    payload = {"sub":username , "user_id" : user_id , "role" : role}
    expiry = datetime.now(timezone.utc) + expiresdelta
    payload["exp"] = expiry
    token = jwt.encode(payload ,SECRET_KEY , algorithm = ALGORITHM )
    return token 

async def get_current_user(token : str = Depends(oauth2)):
    try : 
        payload = jwt.decode(token , SECRET_KEY , algorithms = [ALGORITHM])
        username = payload.get('sub')
        user_id = payload.get('user_id')
        role = payload.get('role')
        if username is None or user_id is None :
            raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED , detail = "No user found")
        return {"username" : username , "user_id" : user_id , "role" : role}
    except JWTError:
            raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED , detail = "No user found")

        


@router.post("/" , status_code = status.HTTP_201_CREATED)
async def create_user(create_user_req:CreateUserReq , db:Session = Depends(get_db)):
    # existing_user = db.query(Users).filter(Users.username == create_user_req.username).first()
    # if existing_user:
    #     raise HTTPException(status_code = 404 , details = "User already exists")
    user = Users(email = create_user_req.email , 
                 username = create_user_req.username , 
                 first_name = create_user_req.first_name ,
                 last_name = create_user_req.last_name, 
                 hashed_password = bcrypt_context.hash(create_user_req.password),
                 role = create_user_req.role,
                 is_active = True,
                 phone_number = create_user_req.phone_number
                 )
    db.add(user)
    db.commit()
    db.refresh(user)
    
@router.post("/token", response_model = Token)
async def login_to_get_access_token(db : Annotated[Session , Depends(get_db)] , form_req : Annotated[OAuth2PasswordRequestForm , Depends()]):
    user = authen(form_req.username , form_req.password , db)
    if not user:
        raise HTTPException(status_code=404 , detail = "User not found")
    token = create_token(user.username , user.id, user.role, timedelta(minutes = 20))
    return {"access_token":token , "token_type":"bearer"}

@router.get("/all_users")
async def get_all_users(db :Session = Depends(get_db)):
    result= db.query(Users).all()
    if result is None:
        raise HTTPException(status_code = 404 , detail = "No users found")
    return result




# eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJtZWhhcjA0IiwiaWQiOjUsImV4cCI6MTc2ODI3OTY0Nn0.uNlZpZEyWCw4cztRuu6Cuw_jAVtszSbJiBKYJp0ni0E
# eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJoYXJzaDA0IiwiaWQiOjYsImV4cCI6MTc2ODI3OTg1NH0.I4AS9vPKNuEqiQaGhU-hsTwF_w3wn9cfg1zEv6eBdKQ' \
# eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJoYXJzaDA0IiwiaWQiOjYsImV4cCI6MTc2ODI3OTg1NH0.I4AS9vPKNuEqiQaGhU-hsTwF_w3wn9cfg1zEv6eBdKQ' \
# eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJtZWhhcjA0IiwiaWQiOjUsImV4cCI6MTc2ODI4MDA2N30.5Mk1AZRYyiyElOBtWorXdsT8vCUBEIyTnWZvkC4EDXA' \
    