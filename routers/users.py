
import phonenumbers
from phonenumbers import NumberParseException
from starlette import status
from fastapi import APIRouter , Depends , HTTPException , Query
from schema import CreateUserReq , Token
from models import Users
from typing import Annotated
from sqlalchemy.orm import Session
from database import Sessionlocal
from datetime import timedelta , datetime , timezone
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm , OAuth2PasswordBearer
from jose import jwt , JWTError
from fastapi import APIRouter
from .auth import get_current_user

router = APIRouter(
    prefix = "/user",
    tags = ["Brother send him 2 3 year dagestan and forget"]
)

def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()

bcrypt_context = CryptContext(schemes='bcrypt' , deprecated = 'auto')

user_dependency = Annotated[dict , Depends(get_current_user)]
async def verify_pass(password:str , hash_password : str):
    if bcrypt_context.verify(password ,hash_password):
        return True
    return False
 
@router.get("/all_info")
async def get_all_info(user:user_dependency , db:Session = Depends(get_db)):
    if user is None:
        raise HTTPException(status_code = 404 , detail = "Auth failed")
    result = db.query(Users).filter(Users.id == user.get('user_id')).first()
    if not result:
        raise HTTPException(status_code=404 , detail = "No user found")
    return result

@router.put("/change_password" , status_code = status.HTTP_202_ACCEPTED)
async def change_password(user:user_dependency , old_password : str ,new_password:str, db:Session = Depends(get_db)):
    if user is None:
        raise HTTPException(status_code = 404 , detail = "Auth failed")
    result = db.query(Users).filter(Users.id == user.get('user_id')).first()
    if result is None:
        raise HTTPException(status_code=404 ,  detail = "No user found")
    is_valid = verify_pass(old_password , result.hashed_password)
    if not is_valid:
        raise HTTPException(status_code = 404 , detail = "Password didn't matched")
    hash_pass = bcrypt_context.hash(new_password)
    result.hashed_password = hash_pass
    db.commit()
    return {"Password changes man"}


@router.put("/update_phone_number")
async def update_phone_number(user: user_dependency, updated_phone_number: str, db: Session = Depends(get_db)):
    if not user:
        raise HTTPException(status_code=401, detail="Auth failed")

    try:
        # Parse the number (assuming a default region like "US" if no + prefix is provided)
        parsed_number = phonenumbers.parse(updated_phone_number, "US")

        # Check if the number is actually valid
        if not phonenumbers.is_valid_number(parsed_number):
            raise HTTPException(status_code=400, detail="Invalid phone number format.")

        # Convert to standard E.164 format (e.g., +12025550123)
        formatted_number = phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.E164)

    except NumberParseException:
        raise HTTPException(status_code=400, detail="Could not parse phone number. Include country code.")

    # Proceed to update database
    result = db.query(Users).filter(Users.id == user.get("user_id")).first()
    if not result:
        raise HTTPException(status_code=404, detail="User not found")

    result.phone_number = formatted_number
    db.commit()
    
    return {"message": "Phone number updated", "new_number": formatted_number}