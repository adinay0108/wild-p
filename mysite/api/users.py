from gc import get_debug
from fastapi import APIRouter, HTTPException, Depends
from fastapi.openapi.utils import status_code_ranges
from sqlalchemy.sql.functions import session_user

from mysite.database.models import UserProfile
from mysite.database.schema import UserProfileOutSchema, UserProfileInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


user_router = APIRouter(prefix='/users', tags=['Users_CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@user_router.post('/', response_model=UserProfileOutSchema)
async def user_create(user: UserProfileInputSchema, db: Session = Depends(get_db)):
    user_db = UserProfile(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@user_router.get('/', response_model=List[UserProfileOutSchema])
async def user_list( db: Session = Depends(get_db)):
    return db.query(UserProfile).all()

@user_router.get('/{user_id}', response_model=UserProfileOutSchema)
async def user_detail(user_id:int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id==user_id).first()


    if not user_db:
        raise HTTPException(detail='Нет такой информации', status_code=400)
    return user_db

@user_router.put('/{user_id}/')
async def update_users(user_id: int, user: UserProfileInputSchema,
                          db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()

    if not user_db:
        raise HTTPException(detail='Нет такой информации', status_code=400)
    for user_key, user_value in user.dict().items():
        setattr(UserProfile, user_key, user_value)

    db.commit()
    db.refresh(user_db)
    return {'message': 'категории поменялсь'}

@user_router.delete('/{user_id}/', response_model=dict)
async def delete_users(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()

    if not user_db:
        raise HTTPException(detail='Нет такой информации', status_code=400)

    db.delete(user_db)
    db.commit()
    return {'message': 'категории удалились'}