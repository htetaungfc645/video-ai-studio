from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from models import User
from auth import hash_pw, verify_pw, create_token
from database import get_db

router = APIRouter()

class AuthBody(BaseModel):
    email: EmailStr
    password: str

@router.post("/register")
def register(body: AuthBody, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == body.email).first():
        raise HTTPException(400, "Email exists")
    u = User(email=body.email, hashed_pw=hash_pw(body.password), credits=100)
    db.add(u); db.commit(); db.refresh(u)
    return {"token": create_token(u.id), "credits": u.credits}

@router.post("/login")
def login(body: AuthBody, db: Session = Depends(get_db)):
    u = db.query(User).filter(User.email == body.email).first()
    if not u or not verify_pw(body.password, u.hashed_pw):
        raise HTTPException(401, "Bad credentials")
    return {"token": create_token(u.id), "credits": u.credits, "is_pro": u.is_pro}