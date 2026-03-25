"""
recommender.py -- 3 ұсыныс алгоритмі: popularity, content, hybrid.
"""

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


def find_book(df, query):
    """Атауы бойынша кітап іздейді."""
    mask = df["title"].str.contains(query, case=False, na=False)
    return df[mask].index[0] if mask.any() else None


def recommend_popular(df, genre=None, top_n=10):
    data = df.copy()
    if genre and genre != "All":
        data = data[data["genre"] == genre]
    return (
        data.sort_values(["rating", "price"], ascending=[False, True])
        [["title", "genre", "rating", "price"]]
        .head(top_n)
        .reset_index(drop=True)
    )


def recommend_content(query, df, tfidf_matrix, top_n=10):
    """TF-IDF + Cosine Similarity."""
    idx = find_book(df, query)
    if idx is None:
        return None
    sim = cosine_similarity(tfidf_matrix[idx:idx+1], tfidf_matrix).flatten()
    sim[idx] = -1
    top = sim.argsort()[::-1][:top_n]
    res = df.loc[top, ["title", "genre", "rating", "price"]].copy()
    res["similarity"] = sim[top]
    return res.reset_index(drop=True)


def recommend_hybrid(query, df, tfidf_matrix, alpha=0.6, top_n=10):
    """alpha * content_sim + (1-alpha) * norm_rating."""
    idx = find_book(df, query)
    if idx is None:
        return None
    sim = cosine_similarity(tfidf_matrix[idx:idx+1], tfidf_matrix).flatten()
    score = alpha * sim + (1 - alpha) * df["norm_rating"].values
    score[idx] = -1
    top = score.argsort()[::-1][:top_n]
    res = df.loc[top, ["title", "genre", "rating", "price"]].copy()
    res["score"] = score[top]
    return res.reset_index(drop=True)