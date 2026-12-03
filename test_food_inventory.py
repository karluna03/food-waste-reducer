import pytest

from database import FoodRepository
from services import FoodService


def test_add_food(tmp_path):
    repository = FoodRepository(tmp_path / "test.db")
    service = FoodService(repository)

    service.add_food("Milk", "2026-12-05", "Fridge")

    inventory = service.get_inventory()

    assert ("Milk", "2026-12-05", "Fridge") in inventory


def test_data_persistence(tmp_path):
    db_path = tmp_path / "test.db"

    repository = FoodRepository(db_path)
    service = FoodService(repository)

    service.add_food("Apples", "2026-12-10", "Pantry")

    new_repository = FoodRepository(db_path)
    new_service = FoodService(new_repository)

    assert ("Apples", "2026-12-10", "Pantry") in (
        new_service.get_inventory()
    )


def test_missing_food_name(tmp_path):
    repository = FoodRepository(tmp_path / "test.db")
    service = FoodService(repository)

    with pytest.raises(ValueError):
        service.add_food("", "2026-12-05", "Fridge")

    assert service.get_inventory() == []


def test_missing_expiration_date(tmp_path):
    repository = FoodRepository(tmp_path / "test.db")
    service = FoodService(repository)

    with pytest.raises(ValueError):
        service.add_food("Milk", "", "Fridge")

    assert service.get_inventory() == []


def test_invalid_expiration_date(tmp_path):
    repository = FoodRepository(tmp_path / "test.db")
    service = FoodService(repository)

    with pytest.raises(ValueError):
        service.add_food("Milk", "invalid-date", "Fridge")

    assert service.get_inventory() == []