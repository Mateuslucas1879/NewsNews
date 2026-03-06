SITE_URL = "https://news.ycombinator.com/"

DATABASE_URL = "sqlite:///data/news.db"

OUTPUT_FILE = "data/news.xlsx"

MAX_NEWS = 50

KEYWORD_SCORES = {
    "python": 5,
    "java": 5,
    "c++": 5,
    "c#": 5,
    "php": 5,
    "javascript": 5,
    "golang": 5,
    "rust": 5,

    "ai": 4,
    "machine learning": 4,
    "deep learning": 4,
    "neural network": 4,

    "open source": 4,
    "github": 4,

    "developer": 3,
    "programming": 3,
    "software": 3,
    "backend": 3,
    "frontend": 3,

    "database": 3,
    "postgres": 3,
    "mysql": 3,

    "linux": 3,
    "kernel": 3,

    "startup": 2,
    "engineering": 2,
}

MIN_SCORE = 3

REQUEST_TIMEOUT = 10

