"""
processing.py -- деректерді тазарту, TF-IDF есептеу.
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import MinMaxScaler


def to_dataframe(books_list):
    df = pd.DataFrame(books_list)
    df = df.dropna(subset=["title"])
    df = df.drop_duplicates(subset=["title"], keep="first").reset_index(drop=True)
    return df


def build_tags(df):
    """Жанр + сипаттамадан мәтіндік тег құрады."""
    def _tag(row):
        g = str(row.get("genre", "")).lower().replace(" ", "_")
        d = str(row.get("description", "")).lower()
        return f"{g} {g} {g} {d}"  # жанрды 3 рет -- салмақ арттыру
    df["tags"] = df.apply(_tag, axis=1)
    return df


def compute_tfidf(df):
    vec = TfidfVectorizer(max_features=5000, stop_words="english", min_df=2)
    matrix = vec.fit_transform(df["tags"])
    return matrix, vec


def add_scores(df):
    """rating -> [0,1], price -> price_score (арзан = жоғары)."""
    sc = MinMaxScaler()
    df["norm_rating"] = sc.fit_transform(df[["rating"]])
    df["price_score"] = 1 - sc.fit_transform(df[["price"]])
    return df