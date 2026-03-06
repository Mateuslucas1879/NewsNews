from bs4 import BeautifulSoup
from newsnews.config.settings import MAX_NEWS,KEYWORD_SCORES,MIN_SCORE


class NewsParser:
    def calcular_score(self,text):
        score = 0
        text_lower = text.lower()
        for keyword, value in KEYWORD_SCORES.items():
            if keyword in text_lower:
                score += value
        return score

    def parse(self,html):
        soup = BeautifulSoup(html, "html.parser")
        new_list = []
        links = soup.select("a")

        for link in links:
            title = link.get_text(strip=True)
            url = link.get("href")
            if not title or not url:
                continue
            if not url.startswith("http"):
                continue
            score = self.calcular_score(title)
            if score >= MIN_SCORE:
                new_list.append({"title":title,"url": url,"score":score})

            if len(new_list) >= MAX_NEWS:
                break
        return new_list