import csv
import os
from flask import Flask, render_template, request, jsonify
from smart_search import MarketplaceSearchEngine, ProductTrie
from recommendation_engine import ProductRecommendationGraph

app = Flask(__name__)

# Load products from data/products.csv (with fallback sample data if file is missing)
def get_products():
    products = []
    csv_path = os.path.join('data', 'products.csv')
    if os.path.exists(csv_path):
        with open(csv_path, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for idx, row in enumerate(reader):
                # Normalize keys in case CSV uses title/product_name
                name = row.get('name') or row.get('product_name') or row.get('title') or f"Product {idx+1}"
                category = row.get('category') or 'General'
                price = row.get('price') or 0
                products.append({
                    'id': row.get('id', idx + 1),
                    'name': name,
                    'category': category,
                    'price': price
                })
    else:
        products = [
            {'id': 1, 'name': 'Apple MacBook Air M2', 'category': 'Electronics', 'price': 99900},
            {'id': 2, 'name': 'Dell XPS 13 Laptop', 'category': 'Electronics', 'price': 85000},
            {'id': 3, 'name': 'Sony WH-1000XM5 Headphones', 'category': 'Electronics', 'price': 29990},
            {'id': 4, 'name': 'Samsung Galaxy S24', 'category': 'Mobiles', 'price': 74999},
            {'id': 5, 'name': 'Apple iPhone 15', 'category': 'Mobiles', 'price': 79900},
            {'id': 6, 'name': 'Nike Air Zoom Running Shoes', 'category': 'Footwear', 'price': 8995},
            {'id': 7, 'name': 'Adidas Ultraboost Shoes', 'category': 'Footwear', 'price': 11999}
        ]
    return products

# Initialize all DSA Engines once at startup
products_data = get_products()
search_engine = MarketplaceSearchEngine(products_data)
rec_graph = ProductRecommendationGraph(products_data)

autocomplete_trie = ProductTrie()
for item in products_data:
    autocomplete_trie.insert(item['name'])


# ROUTE 1: Homepage & Product Catalog
@app.route('/')
def index():
    return render_template('index.html', products=products_data)


# ROUTE 2: Trie Autocomplete API (JSON)
@app.route('/autocomplete')
def autocomplete():
    prefix = request.args.get('q', '')
    suggestions = autocomplete_trie.autocomplete(prefix, limit=5)
    return jsonify(suggestions)


# ROUTE 3: Search Results, Algorithm Benchmark & Graph Recommendations
@app.route('/search', methods=['GET', 'POST'])
def search():
    query = request.args.get('q', '') or request.form.get('q', '')
    if not query.strip():
        return render_template('index.html', products=products_data)

    search_data = search_engine.run_benchmark(query)
    recommendations = rec_graph.get_recommendations(query, top_k=4)

    return render_template(
        'search_results.html',
        query=query,
        products=search_data['primary_results'],
        benchmarks=search_data['benchmarks'],
        recommendations=recommendations,
        total_products=search_data['total_catalog_size']
    )


if __name__ == '__main__':
    app.run(debug=True)
