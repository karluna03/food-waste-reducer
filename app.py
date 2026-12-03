import tkinter as tk
from tkinter import ttk, messagebox

from database import FoodRepository
from services import FoodService


repository = FoodRepository()
service = FoodService(repository)


def refresh_inventory():
    for item in inventory.get_children():
        inventory.delete(item)

    for food in service.get_inventory():
        inventory.insert("", tk.END, values=food)


def add_food():
    try:
        service.add_food(
            name_entry.get(),
            date_entry.get(),
            location_entry.get()
        )

        refresh_inventory()

        name_entry.delete(0, tk.END)
        date_entry.delete(0, tk.END)

        status_label.config(
            text="Food item saved successfully!",
            foreground="green"
        )

    except ValueError as error:
        messagebox.showerror("Invalid Input", str(error))


root = tk.Tk()
root.title("Food Waste Reducer")
root.geometry("700x500")

ttk.Label(
    root,
    text="Food Waste Reducer",
    font=("Arial", 22, "bold")
).pack(pady=15)

form = ttk.Frame(root)
form.pack(pady=10)

ttk.Label(form, text="Food Name:").grid(
    row=0, column=0, padx=10, pady=5, sticky="w"
)

name_entry = ttk.Entry(form, width=30)
name_entry.grid(row=0, column=1, pady=5)

ttk.Label(form, text="Expiration Date (YYYY-MM-DD):").grid(
    row=1, column=0, padx=10, pady=5, sticky="w"
)

date_entry = ttk.Entry(form, width=30)
date_entry.grid(row=1, column=1, pady=5)

ttk.Label(form, text="Storage Location:").grid(
    row=2, column=0, padx=10, pady=5, sticky="w"
)

location_entry = ttk.Combobox(
    form,
    values=["Fridge", "Pantry"],
    state="readonly",
    width=27
)
location_entry.grid(row=2, column=1, pady=5)
location_entry.set("Fridge")

ttk.Button(
    root,
    text="Add Food Item",
    command=add_food
).pack(pady=10)

status_label = ttk.Label(root, text="")
status_label.pack()

ttk.Label(
    root,
    text="My Food Inventory",
    font=("Arial", 16, "bold")
).pack(pady=10)

inventory = ttk.Treeview(
    root,
    columns=("name", "expiration", "location"),
    show="headings",
    height=8
)

inventory.heading("name", text="Food Name")
inventory.heading("expiration", text="Expiration Date")
inventory.heading("location", text="Storage Location")

inventory.column("name", width=200)
inventory.column("expiration", width=200)
inventory.column("location", width=200)

inventory.pack(padx=20, pady=10)

refresh_inventory()

root.mainloop()