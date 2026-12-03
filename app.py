import tkinter as tk
from tkinter import ttk, messagebox

from database import FoodRepository
from services import FoodService

import logging
import sqlite3
from uuid import uuid4
from logging_config import log_event


class FoodWasteApp:
    def __init__(self, root, db_name="food_waste.db"):
        self.root = root
        self.repository = FoodRepository(db_name)
        self.service = FoodService(self.repository)

        self.configure_window()
        self.create_food_form()
        self.create_controls()
        self.create_inventory_table()
        self.refresh_inventory()

    def configure_window(self):
        self.root.title("Food Waste Reducer")
        self.root.geometry("700x500")

        ttk.Label(
            self.root,
            text="Food Waste Reducer",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

    def create_food_form(self):
        form = ttk.Frame(self.root)
        form.pack(pady=10)

        ttk.Label(form, text="Food Name:").grid(
            row=0, column=0, padx=10, pady=5, sticky="w"
        )

        self.name_entry = ttk.Entry(form, width=30)
        self.name_entry.grid(row=0, column=1, pady=5)

        ttk.Label(form, text="Expiration Date (YYYY-MM-DD):").grid(
            row=1, column=0, padx=10, pady=5, sticky="w"
        )

        self.date_entry = ttk.Entry(form, width=30)
        self.date_entry.grid(row=1, column=1, pady=5)

        ttk.Label(form, text="Storage Location:").grid(
            row=2, column=0, padx=10, pady=5, sticky="w"
        )

        self.location_entry = ttk.Combobox(
            form,
            values=["Fridge", "Pantry"],
            state="readonly",
            width=27
        )

        self.location_entry.grid(row=2, column=1, pady=5)
        self.location_entry.set("Fridge")

    def create_controls(self):
        self.add_button = ttk.Button(
            self.root,
            text="Add Food Item",
            command=self.add_food
        )

        self.add_button.pack(pady=10)

        self.status_label = ttk.Label(self.root, text="")
        self.status_label.pack()

    def create_inventory_table(self):
        ttk.Label(
            self.root,
            text="My Food Inventory",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        self.inventory = ttk.Treeview(
            self.root,
            columns=("name", "expiration", "location"),
            show="headings",
            height=8
        )

        self.inventory.heading("name", text="Food Name")
        self.inventory.heading("expiration", text="Expiration Date")
        self.inventory.heading("location", text="Storage Location")

        self.inventory.column("name", width=200)
        self.inventory.column("expiration", width=200)
        self.inventory.column("location", width=200)

        self.inventory.pack(padx=20, pady=10)

    def refresh_inventory(self):
        for item in self.inventory.get_children():
            self.inventory.delete(item)

        for food in self.service.get_inventory():
            self.inventory.insert("", tk.END, values=food)

    def add_food(self):
        operation_id = uuid4().hex

        log_event(
            "app",
            logging.INFO,
            "food_add_started",
            operation_id,
            "Add food operation started"
        )

        saved = False

        try:
            self.service.add_food(
                self.name_entry.get(),
                self.date_entry.get(),
                self.location_entry.get(),
                operation_id
            )

            saved = True
            self.refresh_inventory()

            self.name_entry.delete(0, tk.END)
            self.date_entry.delete(0, tk.END)

            self.status_label.config(
                text="Food item saved successfully!",
                foreground="green"
            )

            log_event(
                "app",
                logging.INFO,
                "food_add_completed",
                operation_id,
                "Add food operation completed"
            )

        except ValueError as error:
            log_event(
                "app",
                logging.WARNING,
                "food_add_rejected",
                operation_id,
                "Add food operation rejected"
            )

            messagebox.showerror("Invalid Input", str(error))

        except sqlite3.Error as error:
            log_event(
                "app",
                logging.ERROR,
                "food_add_failed",
                operation_id,
                str(error)
            )

            if saved:
                messagebox.showerror(
                    "Database Error",
                    "Food was saved, but the inventory could not refresh. "
                    "Restart the app before trying again."
                )
            else:
                messagebox.showerror(
                    "Database Error",
                    "Unable to save food item. Check app.log."
                )

if __name__ == "__main__":
    root = tk.Tk()
    app = FoodWasteApp(root)
    root.mainloop()