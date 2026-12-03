# M7 – Refactoring Note

## Identified Code Smell

The code smell I identified in my Food Waste Reducer app is Long Method.

The `__init__()` method in `app.py` was responsible for setting up almost the entire user interface. It created the window, input fields, button, status message, and inventory table.

Having all of this code in one method made it harder to read, maintain, and extend.

## Refactoring Performed

I used the Extract Method refactoring technique to separate the code into four smaller methods:

- `configure_window()`
- `create_food_form()`
- `create_controls()`
- `create_inventory_table()`

Each method is responsible for a specific part of the user interface. The `__init__()` method now calls these methods instead of containing all the setup code.

## Behavior Preservation

I ran the same 15 tests from M6 before and after refactoring. All 15 tests passed both times, and no test files were modified.

I also manually tested the application by adding a food item to the Pantry. The application continued to work as expected.

## Improvements

The code is now easier to read, understand, and maintain. If I need to change the food entry form or inventory table in the future, I can go directly to the method responsible for that part of the application.

The refactoring improved the internal structure without changing the existing functionality or appearance of the application.