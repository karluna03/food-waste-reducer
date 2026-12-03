from domain import FoodItem
from database import FoodRepository


class FoodService:
    def __init__(self, repository: FoodRepository):
        self.repository = repository

    def add_food(self, name, expiration_date, storage_location):
        food = FoodItem(
            name=name.strip(),
            expiration_date=expiration_date.strip(),
            storage_location=storage_location
        )

        food.validate()
        self.repository.add_food(food)

    def get_inventory(self):
        return self.repository.get_all_food()