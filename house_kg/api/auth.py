from fastapi import APIRouter,Depends,HTTPException
from house_kg.db.models import UserProfile
from house_kg.db.schema import UserProfileSchema
from house_kg.db.database import SessionLocal
from typing import List
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

auth_router = APIRouter(prefix='/auth', tags=['Auth'])

def get_password_hash(password):
    return pwd_context.hash(password)


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@auth_router.post('/register',response_model=dict)
async def register(user: UserProfileSchema ,db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.username == user.username).first()
    user_email = db.query(UserProfile).filter(UserProfile.email == user.email).first()
    if user_db:
        raise HTTPException(status_code=404,detail='Username yes')
    elif user_email:
        raise HTTPException(status_code=404,detail='Email yes')
    hash_pass = get_password_hash(user.password)
    user_db = UserProfile(
        first_name=user.first_name,
        last_name=user.last_name,
        username=user.username,
        email=user.email,
        age=user.age,
        phone_number=user.phone_number,
        country_user=user.country_user,
        status=user.status,
        password=hash_pass
    )

    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return {'message': 'Created'}