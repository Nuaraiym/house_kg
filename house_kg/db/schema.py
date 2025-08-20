from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr
from .models import ROLE_TYPE,PROPERTY_TYPE, DESIGN_TYPE, DOCUMENT_TYPE


class UserProfileSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    phone_number: Optional[int]
    role: ROLE_TYPE
    created_date: datetime

    class Config:
        from_attributes = True

class PropertySchema(BaseModel):
    id: int
    property_name: str
    seller: str
    title: str
    description: str
    type: PROPERTY_TYPE
    region: str
    city: str
    district: Optional[str]
    address: str
    area: int
    price: int
    design: DESIGN_TYPE
    floor: int
    total_floor: int
    condition: Optional[int]
    images: str
    document: DOCUMENT_TYPE
    created_at: datetime

    class Config:
        from_attributes = True

class ImageSchema(BaseModel):
    id: int
    images: str
    video: str
    property: str

    class Config:
        from_attributes = True

class ReviewSchema(BaseModel):
    id: int
    author: str
    seller: str
    property: str
    rating: int
    comment: str
    created_at: datetime

class Config:
    from_attributes = True

