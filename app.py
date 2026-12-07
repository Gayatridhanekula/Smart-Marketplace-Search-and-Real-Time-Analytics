import csv
import os
from flask import Flask, render_template, request
from smart_search import MarketplaceSearchEngine

app = Flask(__name__)

def get_products():
    products = []
    csv_path = os.path.join('data', 'products.csv')
    with open(csv_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            products.append(row)
    return products

# Load products from data/products.csv and initialize the search engine
products_data = get_products()
search_engine = MarketplaceSearchEngine(products_data)

