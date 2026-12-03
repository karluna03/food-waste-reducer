import pytest

from domain import FoodItem


def test_valid_food_item():
    food = FoodItem("Milk", "2026-12-05", "Fridge")

    food.validate()


def test_empty_food_name():
    food = FoodItem("", "2026-12-05", "Fridge")

    with pytest.raises(ValueError):
        food.validate()


def test_whitespace_food_name():
    food = FoodItem("   ", "2026-12-05", "Fridge")

    with pytest.raises(ValueError):
        food.validate()


def test_empty_expiration_date():
    food = FoodItem("Milk", "", "Fridge")

    with pytest.raises(ValueError):
        food.validate()


def test_invalid_expiration_date():
    food = FoodItem("Milk", "not-a-date", "Fridge")

    with pytest.raises(ValueError):
        food.validate()


def test_impossible_expiration_date():
    food = FoodItem("Milk", "2026-02-30", "Fridge")

    with pytest.raises(ValueError):
        food.validate()


def test_invalid_storage_location():
    food = FoodItem("Milk", "2026-12-05", "Garage")

    with pytest.raises(ValueError):
        food.validate()


def test_valid_pantry_location():
    food = FoodItem("Rice", "2026-12-20", "Pantry")

    food.validate()