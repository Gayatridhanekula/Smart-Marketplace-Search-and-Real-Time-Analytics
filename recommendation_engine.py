import sqlite3
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "marketplace.db"


def load_products():
    with sqlite3.connect(DATABASE_PATH) as connection:
        products = pd.read_sql_query(
            """
            SELECT product_id, title, description, category, price, stock
            FROM products
            """,
            connection
        )

    return products


def build_recommendations(products):
    products["features"] = (
        products["title"].fillna("") + " " +
        products["description"].fillna("") + " " +
        products["category"].fillna("")
    )

    vectorizer = TfidfVectorizer(stop_words="english")
    feature_matrix = vectorizer.fit_transform(products["features"])

    similarity_matrix = cosine_similarity(feature_matrix)

    return similarity_matrix


def recommend_products(product_id, top_n=5):
    products = load_products()

    if products.empty:
        print("No products available in the database.")
        return

    matching_indices = products.index[
        products["product_id"] == product_id
    ].tolist()

    if not matching_indices:
        print("Product ID not found:", product_id)
        return

    similarity_matrix = build_recommendations(products)
    product_index = matching_indices[0]

    similar_indices = similarity_matrix[product_index].argsort()[::-1]
    similar_indices = [
        index for index in similar_indices
        if index != product_index
    ][:top_n]

    print("\n========== AI PRODUCT RECOMMENDATIONS ==========")
    print("Selected product:", products.iloc[product_index]["title"])

    if not similar_indices:
        print("No similar products found.")
        return

    for index in similar_indices:
        product = products.iloc[index]
        score = similarity_matrix[product_index][index]

        print("\nProduct ID:", product["product_id"])
        print("Name:", product["title"])
        print("Category:", product["category"])
        print("Price: Rs.", f"{product['price']:.2f}")
        print("Similarity Score:", f"{score:.4f}")
        print("-" * 45)


def main():
    print("\nSMART MARKETPLACE 2.0 - AI RECOMMENDATION ENGINE")

    if not DATABASE_PATH.exists():
        print("Database not found. Run python database.py first.")
        return

    products = load_products()

    if products.empty:
        print("No products found.")
        return

    print("\nAvailable Products:")
    for _, product in products.iterrows():
        print(product["product_id"], "-", product["title"])

    product_id = input(
        "\nEnter a Product ID for recommendations: "
    ).strip().upper()

    try:
        recommend_products(product_id)
    except Exception as error:
        print("Recommendation error:", error)


if __name__ == "__main__":
    main()
