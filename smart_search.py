import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "marketplace.db"


def search_products(keyword="", category="", min_price=None,
                    max_price=None, sort_by="relevance"):

    conditions = []
    parameters = []

    if keyword.strip():
        conditions.append(
            "(title LIKE ? OR description LIKE ? OR category LIKE ?)"
        )
        term = f"%{keyword.strip()}%"
        parameters.extend([term, term, term])

    if category.strip():
        conditions.append("LOWER(category) = LOWER(?)")
        parameters.append(category.strip())

    if min_price is not None:
        conditions.append("price >= ?")
        parameters.append(min_price)

    if max_price is not None:
        conditions.append("price <= ?")
        parameters.append(max_price)

    where_clause = (
        "WHERE " + " AND ".join(conditions) if conditions else ""
    )

    sort_options = {
        "relevance": "title ASC",
        "price_low": "price ASC",
        "price_high": "price DESC",
        "name": "title ASC"
    }

    if sort_by not in sort_options:
        raise ValueError("Invalid sorting option.")

    if sort_by == "relevance" and keyword.strip():
        order_clause = """
            ORDER BY CASE
                WHEN LOWER(title) = LOWER(?) THEN 0
                WHEN LOWER(title) LIKE LOWER(?) THEN 1
                ELSE 2
            END, title ASC
        """
        parameters.extend([keyword.strip(), f"%{keyword.strip()}%"])
    else:
        order_clause = "ORDER BY " + sort_options[sort_by]

    sql = f"""
        SELECT product_id, title, description, category, price, stock
        FROM products
        {where_clause}
        {order_clause}
    """

    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.row_factory = sqlite3.Row
        results = connection.execute(sql, parameters).fetchall()

        recorded_query = keyword.strip() or category.strip() or "Price filters"

        connection.execute("""
            INSERT INTO search_history (search_query, result_count)
            VALUES (?, ?)
        """, (recorded_query, len(results)))

        return results


def display_results(results):
    print("\n========== INTELLIGENT SEARCH RESULTS ==========")

    if not results:
        print("No matching products found.")
        return

    for p in results:
        print(f"\nProduct ID: {p['product_id']}")
        print(f"Name: {p['title']}")
        print(f"Description: {p['description']}")
        print(f"Category: {p['category']}")
        print(f"Price: Rs. {p['price']:.2f}")
        print(f"Stock: {p['stock']}")
        print("-" * 45)

    print("Total matching products:", len(results))


def main():
    print("\nSMART MARKETPLACE 2.0 - INTELLIGENT SEARCH")

    if not DATABASE_PATH.exists():
        print("Database not found. Run python database.py first.")
        return

    keyword = input("Product name or keyword (optional): ").strip()
    category = input("Category (optional): ").strip()

    try:
        minimum = input("Minimum price (optional): ").strip()
        maximum = input("Maximum price (optional): ").strip()

        min_price = float(minimum) if minimum else None
        max_price = float(maximum) if maximum else None

        if min_price is not None and min_price < 0:
            print("Minimum price cannot be negative.")
            return

        if max_price is not None and max_price < 0:
            print("Maximum price cannot be negative.")
            return

        if min_price is not None and max_price is not None:
            if min_price > max_price:
                print("Minimum price cannot exceed maximum price.")
                return

    except ValueError:
        print("Enter valid numeric prices.")
        return

    print("\n1. Relevance")
    print("2. Price: Low to High")
    print("3. Price: High to Low")
    print("4. Product Name")

    choice = input("Choose sorting option (1-4): ").strip()

    sort_options = {
        "1": "relevance",
        "2": "price_low",
        "3": "price_high",
        "4": "name"
    }

    if choice not in sort_options:
        print("Invalid sorting choice.")
        return

    try:
        results = search_products(
            keyword, category, min_price, max_price,
            sort_options[choice]
        )
        display_results(results)
    except sqlite3.Error as error:
        print("Database search error:", error)


if __name__ == "__main__":
    main()
