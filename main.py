"""
main.py -- жобаны іске қосу.
  python main.py          -> консольде ұсыныстар
  python main.py --web    -> Streamlit интерфейсін ашу
"""

import sys, os


def run_console():
    from scraper import scrape_all
    from processing import to_dataframe, build_tags, compute_tfidf, add_scores
    from recommender import recommend_popular, recommend_content, recommend_hybrid

    # 1. Скрейпинг
    print("=" * 50)
    print("  1. СКРЕЙПИНГ")
    print("=" * 50)
    raw = scrape_all()

    # 2. Өңдеу
    print("\n" + "=" * 50)
    print("  2. ДЕРЕКТЕРДІ ӨҢДЕУ")
    print("=" * 50)
    df = to_dataframe(raw)
    df = build_tags(df)
    df = add_scores(df)
    tfidf_matrix, _ = compute_tfidf(df)
    print(f"Кітаптар: {len(df)}, Санаттар: {df['genre'].nunique()}")
    print(f"TF-IDF: {tfidf_matrix.shape}")

    # 3. Popularity
    print("\n" + "=" * 50)
    print("  3. TOP-10 ЕҢ ЖОҒАРЫ РЕЙТИНГТІ")
    print("=" * 50)
    pop = recommend_popular(df, top_n=10)
    for i, (_, r) in enumerate(pop.iterrows(), 1):
        print(f"  {i:2d}. {r['title'][:40]:40s} | {r['genre']:18s} | r={r['rating']}")

    # 4. Content-Based
    test = "Sapiens"
    print(f"\n{'=' * 50}")
    print(f"  4. CONTENT-BASED: '{test}'")
    print("=" * 50)
    cb = recommend_content(test, df, tfidf_matrix, top_n=10)
    if cb is not None:
        for i, (_, r) in enumerate(cb.iterrows(), 1):
            print(f"  {i:2d}. {r['title'][:40]:40s} | {r['genre']:18s} | sim={r['similarity']:.3f}")
    else:
        print(f"  '{test}' табылмады.")

    # 5. Hybrid
    print(f"\n{'=' * 50}")
    print(f"  5. HYBRID: '{test}'")
    print("=" * 50)
    hy = recommend_hybrid(test, df, tfidf_matrix, alpha=0.6, top_n=10)
    if hy is not None:
        for i, (_, r) in enumerate(hy.iterrows(), 1):
            print(f"  {i:2d}. {r['title'][:40]:40s} | {r['genre']:18s} | score={r['score']:.3f}")

    print("\nАяқталды.")


def run_web():
    os.system(f"{sys.executable} -m streamlit run app.py")


if __name__ == "__main__":
    if "--web" in sys.argv:
        run_web()
    else:
        run_console()