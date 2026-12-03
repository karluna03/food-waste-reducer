import sqlite3

from domain import FoodItem


class FoodRepository:
    def __init__(self, db_name="food_waste.db"):
        self.db_name = db_name
        self.initialize_database()

    def initialize_database(self):
        with sqlite3.connect(self.db_name) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS food_items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    expiration_date TEXT NOT NULL,
                    storage_location TEXT NOT NULL
                )
            """)

    def add_food(self, food: FoodItem):
        with sqlite3.connect(self.db_name) as conn:
            conn.execute("""
                INSERT INTO food_items
                (name, expiration_date, storage_location)
                VALUES (?, ?, ?)
            """, (
                food.name,
                food.expiration_date,
                food.storage_location
            ))

    def get_all_food(self):
        with sqlite3.connect(self.db_name) as conn:
            return conn.execute("""
                SELECT name, expiration_date, storage_location
                FROM food_items
                ORDER BY id
            """).fetchall()