from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.engine import create_engine


Base_url = 'postgresql://postgres:adminadmin@localhost/house_kg'

engine = create_engine(Base_url)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()



