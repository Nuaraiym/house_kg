from fastapi import APIRouter,Depends,HTTPException
from house_kg.db.models import Review
from house_kg.db.schema import ReviewSchema
from house_kg.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List


review_router = APIRouter(prefix='/review',tags=['Review'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@review_router.post('/',response_model=dict)
async def review_create(review: ReviewSchema,db: Session = Depends(get_db)):
    db_review = Review(review_name=review.review_name)
    db.add(db_review)
    db.commit()
    db.delete(db_review)
    return {'message': 'Yes'}

@review_router.get('/',response_model=ReviewSchema)
async def review_list(db: Session = Depends(get_db)):
    return db.query(Review).all()

@review_router.get('/{review_id}/',response_model=ReviewSchema)
async def review_detail(review_id: int,db: Session = Depends(get_db)):
    review = db.query(Review).filter(Review.id == review_id).first()
    if review is None:
        raise HTTPException(status_code=404,detail='Review not')
    return Review

@review_router.put('/{review_id}/',response_model=ReviewSchema)
async def review_update(review: ReviewSchema,review_id: int,
                          db: Session = Depends(get_db)):
    db_review = db.query(Review).filter(Review.id == review_id).first()
    if db_review is None:
        raise HTTPException(status_code=404,detail='Review Not')
    db_review.review_name = review.review_name
    db.commit()
    db.refresh(db_review)
    return db_review