from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from newsnews.config.settings import DATABASE_URL

from newsnews.database.base import Base

engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

def get_engine():
    Base.metadata.create_all(engine)