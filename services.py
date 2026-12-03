import logging
from uuid import uuid4

from domain import FoodItem
from database import FoodRepository
from logging_config import log_event


class FoodService:
    def __init__(self, repository: FoodRepository):
        self.repository = repository

    def add_food(
        self, name, expiration_date,
        storage_location, operation_id=None
    ):
        operation_id = operation_id or uuid4().hex

        food = FoodItem(
            name=name.strip(),
            expiration_date=expiration_date.strip(),
            storage_location=storage_location
        )

        try:
            food.validate()

        except ValueError:
            log_event(
                "service",
                logging.WARNING,
                "food_validation_failed",
                operation_id,
                "Food item failed validation"
            )
            raise

        log_event(
            "service",
            logging.INFO,
            "food_validation_passed",
            operation_id,
            "Food item passed validation"
        )

        self.repository.add_food(food, operation_id)

    def get_inventory(self):
        return self.repository.get_all_food()