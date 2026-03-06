import requests
from newsnews.config.settings import SITE_URL,REQUEST_TIMEOUT

class NewsScraper:
    def fetch_news(self):
        response = requests.get(SITE_URL, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return response.text


