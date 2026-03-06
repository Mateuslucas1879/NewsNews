from newsnews.database.connection import get_engine
from newsnews.database.repository import NewsRepository
import newsnews.models

from newsnews.scraper.scraper import NewsScraper
from newsnews.parser.parser import NewsParser
from newsnews.exporters.excel import ExcelExporter


def main():
    get_engine()

    scraper = NewsScraper()
    parser = NewsParser()
    repository = NewsRepository()
    exporter = ExcelExporter()

    html = scraper.fetch_news()
    news = parser.parse(html)

    new_list = sorted(news, key=lambda x: x["score"], reverse=True)

    saven = 0

    for item in new_list:
        print(item["title"])
        print(item["url"])
        print()

        repository.save_news(
            item["title"],
            item["url"],
        )

        saven += 1

    print(f"Noticias encontradas: {len(news)}")
    print(f"Noticias processadas: {saven}")

    exporter.export_news()


if __name__ == "__main__":
    main()