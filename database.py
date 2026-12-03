import sqlite3
import logging
from uuid import uuid4

from domain import FoodItem
from logging_config import log_event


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

    def add_food(self, food: FoodItem, operation_id=None):
        operation_id = operation_id or uuid4().hex

        try:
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

        except sqlite3.Error as error:
            log_event(
                "database",
                logging.ERROR,
                "food_database_failed",
                operation_id,
                str(error)
            )
            raise

        log_event(
            "database",
            logging.INFO,
            "food_database_saved",
            operation_id,
            "Food item saved to SQLite"
        )

    def get_all_food(self):
        with sqlite3.connect(self.db_name) as conn:
            return conn.execute("""
                SELECT name, expiration_date, storage_location
                FROM food_items
                ORDER BY id
            """).fetchall()