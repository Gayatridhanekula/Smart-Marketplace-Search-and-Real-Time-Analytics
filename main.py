
import csv
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "products.csv"


def load_products():
    products = []

    if not DATA_FILE.exists():
        print("ERROR: products.csv not found:", DATA_FILE)
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8-sig", newline="") as file:
            lines = (line for line in file if line.strip())
            reader = csv.DictReader(lines)

            if not reader.fieldnames:
                print("ERROR: CSV header is missing.")
                return []

            reader.fieldnames = [h.strip() for h in reader.fieldnames]

            required = [
                "product_id", "title", "description",
                "category", "price", "stock", "version"
            ]

            if not all(column in reader.fieldnames for column in required):
                print("ERROR: Incorrect CSV headings:", reader.fieldnames)
                return []

            for row in reader:
                product = {
                    key.strip(): value.strip() if value else ""
                    for key, value in row.items()
                    if key is not None
                }

                if not product.get("product_id"):
                    continue

                product["price"] = float(product["price"])
                product["stock"] = int(product["stock"])
                product["version"] = int(product["version"])

                products.append(product)

        print(f"\nSuccessfully loaded {len(products)} products.")
        return products

    except Exception as error:
        print("CSV loading error:", error)
        return []


def display_products(products):
    print("\n========== PRODUCT CATALOGUE ==========")

    for p in products:
        print(
            f"\nID: {p['product_id']}"
            f"\nName: {p['title']}"
            f"\nDescription: {p['description']}"
            f"\nCategory: {p['category']}"
            f"\nPrice: Rs. {p['price']:.2f}"
            f"\nStock: {p['stock']}"
            f"\nVersion: {p['version']}"
        )
        print("-" * 45)

    print("\nTotal products:", len(products))


def linear_search(products, keyword):
    results = []
    comparisons = 0

    keyword = keyword.lower().strip()

    start = time.perf_counter()

    for p in products:
        comparisons += 1

        if (
            keyword in p["title"].lower()
            or keyword in p["description"].lower()
            or keyword in p["category"].lower()
        ):
            results.append(p)

    end = time.perf_counter()

    execution_time = (end - start) * 1000

    return results, comparisons, execution_time


def main():
    print("\n==============================================")
    print("       SMART MARKETPLACE SEARCH SYSTEM")
    print("==============================================")

    products = load_products()

    if not products:
        print("No products loaded. Check data/products.csv.")
        return

    while True:
        print("\n----------- MAIN MENU -----------")
        print("1. Display all products")
        print("2. Search products")
        print("3. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            display_products(products)

        elif choice == "2":
            keyword = input("Enter search keyword: ").strip()

            if not keyword:
                print("Please enter a keyword.")
                continue

            results, comparisons, execution_time = linear_search(
                products, keyword
            )

            print("\n----------- SEARCH RESULTS -----------")

            if results:
                display_products(results)
            else:
                print("No matching products found.")

            print("\n----------- SEARCH ANALYTICS -----------")
            print("Algorithm: Linear Search")
            print("Comparisons:", comparisons)
            print(f"Execution time: {execution_time:.6f} milliseconds")
            print("Matching products:", len(results))

        elif choice == "3":
            print("Thank you for using Smart Marketplace Search System!")
            break

        else:
            print("Invalid choice. Enter 1, 2, or 3.")


if __name__ == "__main__":
    main()


