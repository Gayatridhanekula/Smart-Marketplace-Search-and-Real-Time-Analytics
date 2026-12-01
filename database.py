import csv
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "marketplace.db"
CSV_PATH = BASE_DIR / "data" / "products.csv"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'customer',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS products (
            product_id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT,
            category TEXT,
            price REAL NOT NULL CHECK(price >= 0),
            stock INTEGER NOT NULL DEFAULT 0 CHECK(stock >= 0),
            version INTEGER DEFAULT 1,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS search_history (
            search_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            search_query TEXT NOT NULL,
            result_count INTEGER DEFAULT 0,
            searched_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(user_id)
                ON DELETE SET NULL
        );

        CREATE TABLE IF NOT EXISTS carts (
            cart_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            status TEXT DEFAULT 'active',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(user_id)
                ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS cart_items (
            cart_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            cart_id INTEGER NOT NULL,
            product_id TEXT NOT NULL,
            quantity INTEGER NOT NULL DEFAULT 1 CHECK(quantity > 0),
            FOREIGN KEY(cart_id) REFERENCES carts(cart_id)
                ON DELETE CASCADE,
            FOREIGN KEY(product_id) REFERENCES products(product_id),
            UNIQUE(cart_id, product_id)
        );

        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            total_amount REAL NOT NULL DEFAULT 0,
            order_status TEXT DEFAULT 'pending',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(user_id)
        );

        CREATE TABLE IF NOT EXISTS order_items (
            order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_id TEXT NOT NULL,
            quantity INTEGER NOT NULL CHECK(quantity > 0),
            unit_price REAL NOT NULL,
            FOREIGN KEY(order_id) REFERENCES orders(order_id)
                ON DELETE CASCADE,
            FOREIGN KEY(product_id) REFERENCES products(product_id)
        );

        CREATE TABLE IF NOT EXISTS wishlists (
            wishlist_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            product_id TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(user_id)
                ON DELETE CASCADE,
            FOREIGN KEY(product_id) REFERENCES products(product_id),
            UNIQUE(user_id, product_id)
        );

        CREATE INDEX IF NOT EXISTS idx_product_category
        ON products(category);

        CREATE INDEX IF NOT EXISTS idx_product_title
        ON products(title);

        CREATE INDEX IF NOT EXISTS idx_search_user
        ON search_history(user_id);
        """)

    print("Database tables created successfully!")


def import_products_from_csv():
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {CSV_PATH}")

    required = {
        "product_id", "title", "description",
        "category", "price", "stock", "version"
    }

    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
            raise ValueError("CSV columns do not match requirements.")

        imported = 0

        with get_connection() as connection:
            for row in reader:
                if not row["product_id"] or not row["title"]:
                    continue

                connection.execute("""
                    INSERT OR IGNORE INTO products
                    (product_id, title, description, category,
                     price, stock, version)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    row["product_id"], row["title"], row["description"],
                    row["category"], float(row["price"]),
                    int(row["stock"]), int(row["version"])
                ))
                imported += 1

    print(f"CSV records processed: {imported}")


def display_products():
    with get_connection() as connection:
        products = connection.execute(
            "SELECT * FROM products ORDER BY product_id"
        ).fetchall()

        print("\n========== MARKETPLACE PRODUCTS ==========")
        for product in products:
            print(
                f"{product['product_id']} | {product['title']} | "
                f"Rs.{product['price']} | Stock: {product['stock']}"
            )
        print("==========================================")


if __name__ == "__main__":
    print("SMART MARKETPLACE 2.0")
    print("Starting database initialization...\n")
    initialize_database()
    import_products_from_csv()
    display_products()
    print("\nDatabase setup completed successfully!")
    print(f"Database location: {DATABASE_PATH}")
