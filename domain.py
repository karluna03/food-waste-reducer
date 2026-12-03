from dataclasses import dataclass
from datetime import date


@dataclass
class FoodItem:
    name: str
    expiration_date: str
    storage_location: str

    def validate(self):
        if not self.name.strip():
            raise ValueError("Food name is required.")

        if not self.expiration_date.strip():
            raise ValueError("Expiration date is required.")

        try:
            date.fromisoformat(self.expiration_date)
        except ValueError:
            raise ValueError("Enter a valid date in YYYY-MM-DD format.")

        if self.storage_location not in ("Fridge", "Pantry"):
            raise ValueError("Select Fridge or Pantry.")