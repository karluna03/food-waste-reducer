# M8 – Operational Runbook

## Food Waste Reducer – Food Item Fails to Save

### Observable Symptom

The user enters valid food information and clicks the Add Food Item button, but the new food item does not appear in the inventory.

The application may display the following error message:

"Unable to save food item. Check app.log."

### Possible Cause

The SQLite database may be locked because another application or process is accessing it and holding a database lock. This can prevent the Food Waste Reducer from saving new food items.

### How to Confirm the Problem

1. Open the food-waste-reducer project folder in VS Code.
2. Locate and open the `app.log` file in the main project folder.
3. Look for the most recent `food_add_failed` event.
4. Copy its `operation_id`.
5. Search the log file for other records with the same operation ID.
6. Check whether the operation contains the following events:

| Event | Level |
|---|---|
| food_add_started | INFO |
| food_validation_passed | INFO |
| food_database_failed | ERROR |
| food_add_failed | ERROR |

7. Check the message field of the `food_database_failed` record. If it contains "database is locked," this confirms that a database lock prevented the item from being saved.

If the logs show `food_validation_failed` instead, the problem is related to invalid user input rather than a database lock.

### Resolution Steps

1. Close the Food Waste Reducer application.
2. Close any other instances of the application.
3. Close any database viewing or editing programs that may be accessing `food_waste.db`.
4. Make sure no other known processes are actively using the database.
5. Open the terminal in the main project folder.
6. Restart the application using:

   `python app.py`

7. Check whether the original food item is already in the inventory before attempting to add it again.
8. If the item is missing, enter the food information again and click Add Food Item.

Do not delete the `food_waste.db` file because it contains the user's saved inventory.

### How to Verify Recovery

Confirm that the food item appears in the inventory and that the application displays its success message.

Open `app.log` and check that the new operation contains the following events:

- `food_add_started`
- `food_validation_passed`
- `food_database_saved`
- `food_add_completed`

All four events should have the same operation ID and an INFO logging level.

Close and reopen the application to confirm that the food item remains in the inventory.

### If the Problem Continues

If the database remains locked after following these steps, stop attempting to save new food items and contact the application maintainer.

Provide the following information:

- The time the error occurred.
- The operation ID.
- The related structured log records.
- The database error message.
- The troubleshooting steps already attempted.

Keep the existing database file safe to prevent data loss.