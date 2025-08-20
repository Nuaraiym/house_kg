from .database import Base
from sqlalchemy import ForeignKey, Integer, String, DateTime, Enum, Text, DECIMAL
from sqlalchemy.orm import Mapped,mapped_column,relationship
from datetime import datetime
from typing import Optional,List
from enum import Enum as PyEnum


class ROLE_TYPE(str,PyEnum):
    admin = 'admin'
    seller = 'seller'
    buyer = 'buyer'

class UserProfile(Base):
    __tablename__ = 'userprofile'

    id: Mapped[int] = mapped_column(Integer,autoincrement=True,primary_key=True)
    first_name: Mapped[str] = mapped_column(String(32))
    last_name: Mapped[str] = mapped_column(String(32))
    username: Mapped[str] = mapped_column(String,unique=False)
    email: Mapped[str] = mapped_column(String,unique=True,)
    password: Mapped[str] = mapped_column(String,unique=False)
    phone_number: Mapped[Optional[str]] = mapped_column(String,nullable=True)
    role: Mapped[ROLE_TYPE] = mapped_column(Enum(ROLE_TYPE),default=ROLE_TYPE.seller)
    created_at: Mapped[datetime] = mapped_column(DateTime,default=datetime)
    property_seller: Mapped[List['Property']] = relationship('Property',back_populates='seller',
                                                             cascade='all,delete-orphan')
    review_author: Mapped[List['Review']] = relationship('Review',back_populates='author',
                                                         cascade='all,delete-orphan')
    review_seller: Mapped[List['Review']] = relationship('Review',back_populates='seller',
                                                         cascade='all,delete-orphan')

class PROPERTY_TYPE(str,PyEnum):
    single_story = 'single_story'
    multi_storey = 'multi_storey'
    low_rise = 'low_rise'

class DESIGN_TYPE(str,PyEnum):
    panel = 'panel'
    brick = 'brick'
    monolithic = 'monolithic'

class DOCUMENT_TYPE(str,PyEnum):
    purchase_sale = 'purchase_sale'
    red_book = 'red_book'
    donated = 'donated'
    technical_password = 'technical_password'

class Property(Base):
    __tablename__ = 'property'

    id: Mapped[int] = mapped_column(Integer,autoincrement=True,primary_key=True)
    property_name: Mapped[Optional[str]] = mapped_column(String,nullable=True)
    seller_id: Mapped[int] = mapped_column(ForeignKey('userprofile.id'))
    seller: Mapped[UserProfile] = relationship(UserProfile,back_populates='property_seller')
    title: Mapped[str] = mapped_column(String,nullable=False)
    description: Mapped[str] = mapped_column(Text)
    type: Mapped[PROPERTY_TYPE] = mapped_column(Enum(PROPERTY_TYPE),default=PROPERTY_TYPE.multi_storey)
    region: Mapped[str] = mapped_column(String,nullable=True)
    city: Mapped[str] = mapped_column(String(32))
    district: Mapped[str] = mapped_column(String(64))
    address: Mapped[str] = mapped_column(String,nullable=True)
    area: Mapped[int] = mapped_column(Integer,nullable=True)
    price: Mapped[float] = mapped_column(DECIMAL(10, 2))
    design: Mapped[DESIGN_TYPE] = mapped_column(Enum(DESIGN_TYPE),default=DESIGN_TYPE.brick)
    rooms: Mapped[int] = mapped_column(Integer,nullable=True)
    floor: Mapped[int] = mapped_column(Integer,nullable=True)
    total_floor: Mapped[int] = mapped_column(Integer,nullable=True)
    condition: Mapped[str] = mapped_column(String,nullable=True)
    images: Mapped[str] = mapped_column(String,nullable=True)
    video: Mapped[Optional[str]] = mapped_column(String,nullable=True)
    document: Mapped[DOCUMENT_TYPE] = mapped_column(Enum(DOCUMENT_TYPE),default=DOCUMENT_TYPE.red_book)
    created_at: Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow)
    image_images: Mapped[List['Image']] = relationship('Image',back_populates='images',
                                                           cascade='all,delete-orphan')
    image_video: Mapped[List['Image']] = relationship('Image',back_populates='video',
                                                          cascade='all,delete-orphan')
    image_property: Mapped[List['Image']] = relationship('Image',back_populates='property',
                                                           cascade='all,delete-orphan')
    review_property: Mapped[List['Review']] = relationship('Review',back_populates='property',
                                                         cascade='all,delete-orphan')


class Image(Base):
    __tablename__ = 'image'

    id: Mapped[int] = mapped_column(Integer,autoincrement=True,primary_key=True)
    images_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    images: Mapped[Property] = relationship(Property,back_populates='image_images')
    video_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    video: Mapped[Property] = relationship(Property,back_populates='image_video')
    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    property: Mapped[Property] = relationship(Property,back_populates='image_property')

class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer,autoincrement=True,primary_key=True)
    author_id: Mapped[int] = mapped_column(ForeignKey('userprofile.id'))
    author: Mapped[UserProfile] = relationship(UserProfile,back_populates='review_author')
    seller_id: Mapped[int] = mapped_column(ForeignKey('userprofile.id'))
    seller: Mapped[UserProfile] = relationship(UserProfile,back_populates='review_seller')
    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    property: Mapped[Property] = relationship(Property,back_populates='review_property')
    rating: Mapped[int] = mapped_column(Integer,nullable=True)
    comment: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow)
















