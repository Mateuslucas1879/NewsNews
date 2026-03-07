# NewsNews – Programming Job & Tech News Scraper

NewsNews is a Python project that automatically collects technology news and programming-related job opportunities from multiple websites, ranks them based on relevance, stores them in a database, and exports the results to an Excel file.

The goal of this project is to demonstrate a complete data pipeline using web scraping, data filtering, database storage, and data export.

---

## Features

* Scrapes technology news websites
* Filters content related to programming jobs
* Scores and ranks results based on keywords
* Stores data in a SQLite database
* Exports results to Excel
* Modular and scalable architecture
* Built using modern Python tools

---

## Project Architecture

The project follows a pipeline architecture:

```
Website
   ↓
Scraper
   ↓
Parser
   ↓
Keyword Ranking
   ↓
Database (SQLite)
   ↓
Excel Export
```

---

## Technologies Used

* Python 3
* Poetry (dependency management)
* Requests (HTTP requests)
* BeautifulSoup (HTML parsing)
* SQLAlchemy (database ORM)
* SQLite (database)
* Pandas (data manipulation)
* OpenPyXL (Excel export)

---

## Project Structure

```
NewsNews
│
├── data
│   └── news.db
│
├── src
│   └── newsnews
│
│       ├── main.py
│
│       ├── config
│       │   └── settings.py
│
│       ├── scraper
│       │   └── scraper.py
│
│       ├── parser
│       │   └── parser.py
│
│       ├── models
│       │   └── news.py
│
│       ├── database
│       │   ├── base.py
│       │   ├── connection.py
│       │   └── repository.py
│
│       └── exporters
│           └── excel.py
│
├── pyproject.toml
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```
git clone https://github.com/yourusername/newsnews.git
cd newsnews
```

Install dependencies using Poetry:

```
poetry install
```

Activate the virtual environment:

```
poetry shell
```

---

## Running the Project

Execute the scraper:

```
poetry run python src/newsnews/main.py
```

Example output:

```
Python Developer Internship - Remote
https://example.com/job1

Junior Backend Developer
https://example.com/job2

Noticias encontradas: 10
Noticias processadas: 10
Excel gerado em: data/news.xlsx
```

---

## Output

After execution the project generates:

Database:

```
data/news.db
```

Excel file:

```
data/news.xlsx
```

The Excel file contains:

| Title                       | Link        | Score |
| --------------------------- | ----------- | ----- |
| Python Developer Internship | https://... | 8     |
| Backend Developer           | https://... | 6     |

---

## Keyword Ranking System

The project ranks results using keywords related to programming jobs.

Example scoring:

```
python = +5
java = +5
developer = +3
internship = +4
remote = +2
```

Only results above a minimum score are stored.

---

## Future Improvements

* Add multiple scrapers for different tech websites
* Add LinkedIn and job board integrations
* Implement asynchronous scraping
* Add a REST API
* Add a web dashboard
* Schedule automatic execution with cron

---

## Educational Purpose

This project was built to practice:

* Web scraping
* Data pipelines
* Clean project architecture
* Database integration
* Automation scripts

---

## License

MIT License
