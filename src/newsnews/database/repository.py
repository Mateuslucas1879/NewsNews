from sqlalchemy.exc import IntegrityError

from newsnews.database.connection import Session
from newsnews.models.news import News


class NewsRepository:

    def __init__(self):
        self.session = Session()

    def save_news(self, title: str, url: str):

        news = News(
            title=title,
            link=url
        )

        try:
            self.session.add(news)
            self.session.commit()

        except IntegrityError:
            self.session.rollback()

    def list_news(self):
        return self.session.query(News).all()