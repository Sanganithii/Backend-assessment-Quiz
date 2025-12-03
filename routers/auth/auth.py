from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from common.schema import UserCreate, UserLogin
from common.model import User
from utils.jwt_handler import create_access_token
from common.database_conn import get_db

router = APIRouter()


@router.post("/register")
def register_user(data: UserCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if user:
        raise HTTPException(400, "Email Already Exists")

    new_user = User(email=data.email, name=data.name, is_admin=data.is_admin)
    new_user.set_password(data.password)  

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    print(f'New User Registered, {new_user.name}')

    return {"message": "User Registered"}


@router.post("/login")
def login(form_data: UserLogin , db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form_data.email).first()
    if not user or not user.verify_password(form_data.password):
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    
    access_token = create_access_token({"user_id": user.id})
    return {"access_token": access_token, "token_type": "bearer"}
