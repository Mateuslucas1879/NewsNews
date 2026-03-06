from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.orm import declarative_base
from datetime import datetime
from newsnews.database.base import Base


class News(Base):
    __tablename__ = 'news'

    id = Column(Integer, primary_key=True)
    title = Column(String(300), nullable=False)
    link = Column(String(500), unique=True, nullable=False)
    source = Column(String(100))
    published_at = Column(DateTime)
    summary = Column(Text)

    created_at = Column(DateTime, default=datetime.utcnow)
    content = Column(Text)