from fastapi import Depends,HTTPException,APIRouter
from house_kg.db.models import Property
from house_kg.db.schema import PropertySchema
from house_kg.db.database import SessionLocal
from typing import List
from sqlalchemy.orm import Session


property_router = APIRouter(prefix='/property',tags=['Property'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@property_router.post('/',response_model=PropertySchema)
async def property_create(property: PropertySchema,
                          db: Session = Depends(get_db)):
    db_property = Property(proeprty_name=property.property_name)
    db.add(db_property)
    db.commit()
    db.refresh(db_property)
    return db_property

@property_router.get('/',response_model=List[PropertySchema])
async def property_list(db: Session = Depends(get_db)):
    return db.query(Property).all()

@property_router.get('/{property_id}/',response_model=PropertySchema)
async def property_detail(property_id: int,db: Session = Depends(get_db)):
    property = db.query(Property).filter(Property.id == property_id).first()
    if property is None:
      raise HTTPException(status_code=404,detail='Property Not found')
    return property

@property_router.put('/{property_id}/',response_model=dict)
async def property_update(property: PropertySchema,property_id: int,
                          db: Session = Depends(get_db)):
    db_property = db.query(Property).filter(Property.id == property_id).first()
    if db_property is None:
        raise HTTPException(status_code=404,detail='Property Not Found')
    db_property.property_name = property.property_name
    db.commit()
    db.refresh(db_property)
    return {'message': 'Update'}

@property_router.get('/{property_id}/',response_model=PropertySchema)
async def property_detail(property_id: int,db: Session = Depends(get_db)):
    property = db.query(Property).filter(Property.id == property_id).first()
    if property is None:
      raise HTTPException(status_code=404,detail='Property Not found')
    return property

@property_router.delete('/{property_id}/',response_model=dict)
async def property_delete(property_id: int,db: Session = Depends(get_db)):
    db_property = db.query(Property).filter(Property.id == property_id).first()
    if db_property is None:
        raise HTTPException(status_code=404,detail='Property Not Found')
    db.delete(db_property)
    db.commit()
    return {'message': 'This Property is delete'}