
import csv
import time
from pathlib import Path
from flask import Flask, render_template, request

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "products.csv"


def load_products():
    products = []

    with open(DATA_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(line for line in file if line.strip())

        for row in reader:
            if not row.get("product_id"):
                continue

            row = {key.strip(): value.strip() for key, value in row.items()}
            row["price"] = float(row["price"])
            row["stock"] = int(row["stock"])
            row["version"] = int(row["version"])
            products.append(row)

    return products


products = load_products()


@app.route("/", methods=["GET", "POST"])
def home():
    results = products
    keyword = ""
    comparisons = 0
    execution_time = 0

    if request.method == "POST":
        keyword = request.form.get("keyword", "").strip().lower()

        start = time.perf_counter()

        results = []

        for product in products:
            comparisons += 1

            if (
                keyword in product["title"].lower()
                or keyword in product["description"].lower()
                or keyword in product["category"].lower()
            ):
                results.append(product)

        execution_time = (time.perf_counter() - start) * 1000

    return render_template(
        "index.html",
        products=results,
        keyword=keyword,
        total=len(products),
        comparisons=comparisons,
        execution_time=execution_time
    )


if __name__ == "__main__":
    app.run(debug=True)
