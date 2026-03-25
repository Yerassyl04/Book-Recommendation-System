"""
app.py -- Streamlit веб-интерфейс.
Іске қосу: streamlit run app.py
"""

import streamlit as st
from scraper import scrape_all
from processing import to_dataframe, build_tags, compute_tfidf, add_scores
from recommender import recommend_popular, recommend_content, recommend_hybrid


@st.cache_data(show_spinner="Деректер жиналуда (books.toscrape.com)...")
def load_data():
    raw = scrape_all()
    df = to_dataframe(raw)
    df = build_tags(df)
    df = add_scores(df)
    tfidf_matrix, _ = compute_tfidf(df)
    return df, tfidf_matrix


st.set_page_config(page_title="Book Recommender", layout="wide")
st.title("Кітап ұсыныс жүйесі")
st.caption("books.toscrape.com деректері | TF-IDF + Cosine Similarity")

df, tfidf_matrix = load_data()
st.success(f"{len(df)} кітап, {df['genre'].nunique()} санат жүктелді")

# -- Sidebar --
st.sidebar.header("Баптаулар")
method = st.sidebar.radio("Тәсіл:", ["Popularity", "Content-Based", "Hybrid"])
top_n = st.sidebar.slider("Ұсыныстар саны:", 3, 20, 10)
if method == "Hybrid":
    alpha = st.sidebar.slider("Alpha (content vs rating):", 0.0, 1.0, 0.6, 0.05)

# -- Main --
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Іздеу")
    results = None

    if method == "Popularity":
        genres = ["All"] + sorted(df["genre"].unique().tolist())
        genre = st.selectbox("Санат:", genres)
        results = recommend_popular(df, genre=genre, top_n=top_n)
    else:
        query = st.text_input("Кітап атауы:", placeholder="мыс: Sapiens")
        if query:
            if method == "Content-Based":
                results = recommend_content(query, df, tfidf_matrix, top_n=top_n)
            else:
                results = recommend_hybrid(query, df, tfidf_matrix, alpha=alpha, top_n=top_n)

with col2:
    st.subheader("Ұсыныстар")
    if results is not None and not results.empty:
        show = results.copy()
        show.index = range(1, len(show) + 1)
        st.dataframe(show, use_container_width=True)
        st.bar_chart(show["genre"].value_counts())
    elif results is not None:
        st.warning("Табылмады.")
    else:
        if method != "Popularity":
            st.info("Кітап атауын жазыңыз.")

with st.expander("Барлық деректер"):
    st.dataframe(df[["title", "genre", "rating", "price"]], use_container_width=True)
