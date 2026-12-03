import tkinter as tk

from app import FoodWasteApp


def test_user_can_add_and_view_saved_food(tmp_path):
    db_path = tmp_path / "acceptance.db"

    expected_food = (
        "Carrots",
        "2026-12-09",
        "Fridge"
    )

    root = tk.Tk()

    try:
        app = FoodWasteApp(root, db_path)

        app.name_entry.insert(0, "Carrots")
        app.date_entry.insert(0, "2026-12-09")
        app.location_entry.set("Fridge")

        app.add_button.invoke()
        root.update()

        displayed_food = [
            tuple(app.inventory.item(item)["values"])
            for item in app.inventory.get_children()
        ]

        assert expected_food in displayed_food

        assert (
            app.status_label.cget("text")
            == "Food item saved successfully!"
        )

    finally:
        root.destroy()

    # Reopen the application using the same database.
    new_root = tk.Tk()

    try:
        reopened_app = FoodWasteApp(new_root, db_path)

        saved_food = [
            tuple(reopened_app.inventory.item(item)["values"])
            for item in reopened_app.inventory.get_children()
        ]

        assert expected_food in saved_food

    finally:
        new_root.destroy()