# Prompt-and-Diff Log

## Prompts I Used

I used AI to help me get started with the walking skeleton for my Food Waste Reducer app. I wanted to make sure my code followed the architecture I decided on in M4.

Some of the things I asked AI for help with were:

- How to connect the four layers of my application.
- How to save and retrieve food items using SQLite.
- How to test my application using pytest.
- How to set up GitHub Actions for continuous integration.

## Changes I Made

| AI Suggestion | My Implementation | Why |
|---|---|---|
| Use Tkinter | Used Tkinter | I wanted a simple interface where users could enter food items and view their inventory. |
| Use SQLite | Used SQLite | This matches my architecture decision from M4 and allows food items to remain saved after closing the app. |
| Separate the code into four layers | Created four separate Python files | I wanted my code to follow the architecture I established in M4. |
| Add input validation | Included validation for food names, expiration dates, and storage locations | I wanted to prevent users from entering invalid information. |
| Create automated tests | Added five tests using pytest | I wanted to make sure that storing food, retrieving food, and input validation worked correctly. |
| Use GitHub Actions | Created a CI workflow | I needed a way to automatically check and test my code. |
| Ignore database files | Added `*.db` to my existing `.gitignore` | The database is created locally, so it does not need to be uploaded to GitHub. |

## Biggest Change

The biggest change to my project was connecting the four layers of my application and making them work together.

Before M5, I mainly had requirements, a domain model, and an architecture plan. Now, I have a working application that allows users to add food items and view their inventory. The information is saved in a database and is still available when the application is restarted.

## What I Did Myself

AI helped me with code examples, explanations, and guidance, but I still had to put everything together and make sure it worked.

I created the files in VS Code, ran the application, entered different food items, checked the database, and restarted the application to make sure the information was saved.

I also ran the automated tests, committed and pushed my changes to GitHub, checked the CI workflow, and collected screenshots for my submission.

## Why I Made These Decisions

I wanted to keep my application simple and focus on getting one feature working from beginning to end.

I did not implement every feature from my M2 requirements because the purpose of this milestone was to create a working skeleton. Features such as recipe recommendations, the grocery list, expiration reminders, and the savings dashboard can be added later.

## Final Result

AI was helpful in guiding me through parts of the implementation, but I was responsible for putting the project together and verifying that everything worked.

My final result is a working application that connects all four layers, saves food items in a SQLite database, and uses automated tests and continuous integration to check the code.