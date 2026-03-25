# Book Recommendation System

Web scraping негізіндегі кітап ұсыныс жүйесі.

## Деректер көзі

books.toscrape.com сайтынан BeautifulSoup арқылы 15 санаттағы кітаптар скрейпинг жасалады.

## Құрылым

```
scraper.py      - веб-скрейпинг (requests + BeautifulSoup)
processing.py   - деректерді тазарту, TF-IDF
recommender.py  - ұсыныс алгоритмдері (popularity, content, hybrid)
app.py          - Streamlit веб-интерфейс
main.py         - бас файл
```

## Орнату

```bash
pip install -r requirements.txt
```

## Іске қосу

```bash
python main.py            # консоль
python main.py --web      # веб-интерфейс (Streamlit)
```

## Технологиялар

- Python, requests, BeautifulSoup
- pandas, scikit-learn (TF-IDF, Cosine Similarity)
- Streamlit

![alt text](image.png)