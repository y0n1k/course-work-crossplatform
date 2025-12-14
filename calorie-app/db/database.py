import sqlite3
from utils.helpers import get_data_path


DB_PATH = get_data_path("nutrition.db")


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with get_connection() as conn:
        cur = conn.cursor()

        # Таблиця продуктів
        cur.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                calories_per_100g REAL NOT NULL,
                protein_per_100g REAL NOT NULL,
                fat_per_100g REAL NOT NULL,
                carbs_per_100g REAL NOT NULL,
                fiber_per_100g REAL NOT NULL
            );
        """)

        # Таблиця прийомів їжі
        cur.execute("""
            CREATE TABLE IF NOT EXISTS meals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                meal_type TEXT NOT NULL,
                grams REAL NOT NULL,
                datetime TEXT NOT NULL,
                FOREIGN KEY (product_id) REFERENCES products (id)
            );
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS user_profile (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                sex TEXT NOT NULL,
                age INTEGER NOT NULL,
                height_cm REAL NOT NULL,
                weight_kg REAL NOT NULL,
                goal TEXT NOT NULL
            );
            """)

        conn.commit()
