import pandas as pd
from newsnews.models.news import News
from newsnews.database.connection import Session

class ExcelExporter:
    def export_news(self, filepath="data/news.xlsx"):
        session = Session()
        list_news = session.query(News).all()
        data=[]
        for news in list_news:
            data.append({
                "title": news.title,
                "url":news.link,

            })

        df =pd.DataFrame(data)
        df.to_excel(filepath)
        session.close()
        print(f"Excel gerado em: {filepath}")