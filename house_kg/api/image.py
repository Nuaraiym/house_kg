from fastapi import Depends,HTTPException,APIRouter
from house_kg.db.models import Image
from house_kg.db.schema import ImageSchema
from house_kg.db.database import SessionLocal
from typing import List
from sqlalchemy.orm import Session


image_router = APIRouter(prefix='/image',tags=['Image'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@image_router.post('/',response_model=ImageSchema)
async def image_create(image: ImageSchema,
                          db: Session = Depends(get_db)):
    db_image = Image(proeprty_name=image.image_name)
    db.add(db_image)
    db.commit()
    db.refresh(db_image)
    return db_image

@image_router.get('/',response_model=List[ImageSchema])
async def image_list(db: Session = Depends(get_db)):
    return db.query(Image).all()

@image_router.get('/{image_id}/',response_model=ImageSchema)
async def image_detail(image_id: int,db: Session = Depends(get_db)):
    image = db.query(Image).filter(Image.id == image_id).first()
    if image is None:
      raise HTTPException(status_code=404,detail='Image Not found')
    return image

@image_router.put('/{image_id}/',response_model=dict)
async def image_update(image: ImageSchema,image_id: int,
                          db: Session = Depends(get_db)):
    db_image = db.query(Image).filter(Image.id == image_id).first()
    if db_image is None:
        raise HTTPException(status_code=404,detail='Image Not Found')
    db_image.image_name = image.image_name
    db.commit()
    db.refresh(db_image)
    return {'message': 'Update'}

@image_router.get('/{image_id}/',response_model=ImageSchema)
async def image_detail(image_id: int,db: Session = Depends(get_db)):
    image = db.query(Image).filter(Image.id == image_id).first()
    if image is None:
      raise HTTPException(status_code=404,detail='Image Not found')
    return property

@image_router.delete('/{image_id}/',response_model=dict)
async def image_delete(image_id: int,db: Session = Depends(get_db)):
    db_image = db.query(Image).filter(Image.id == image_id).first()
    if db_image is None:
        raise HTTPException(status_code=404,detail='Image Not Found')
    db.delete(db_image)
    db.commit()
    return {'message': 'This Image is delete'}