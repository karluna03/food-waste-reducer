# Prompt-and-Diff Log

## Prompts I Used

I used AI to help me understand how to test my Food Waste Reducer app and demonstrate that my tests could detect bugs.

Some of the things I asked AI for help with were:

- How to write an acceptance test for my M5 walking skeleton.
- How to write unit tests for my application's validation logic.
- How to generate a coverage report using pytest.
- How to introduce a small bug to test whether my tests could detect it.

## Changes I Made

| AI Suggestion | My Implementation | Why |
|---|---|---|
| Reorganize `app.py` into a class | Used the `FoodWasteApp` class | This allows the acceptance test to interact with the application without automatically starting it. |
| Use a temporary database for testing | Used `tmp_path` | I did not want my tests to change the food items in my actual database. |
| Write an acceptance test | Created `test_acceptance.py` | I wanted to test the process of adding, displaying, and saving food items. |
| Write unit tests | Created `test_domain.py` with eight tests | I wanted to check valid information, missing information, and invalid input. |
| Check whitespace-only food names | Corrected the food name validation | One of my new tests discovered that the domain layer accepted names containing only spaces. |
| Use pytest-cov | Generated a coverage report | I wanted to see how much of my application's code was being tested. |
| Inject a small validation bug | Added an extra space after `Pantry` in `domain.py` | I wanted to test whether my suite could detect a problem affecting a valid storage location. |

## Biggest Change

The biggest change I made was reorganizing my application so that I could test the actual user interface.

Before M6, my tests mainly checked the application service and database. My new acceptance test interacts with the actual interface by entering food information, using the Add Food Item button, and checking that the food remains saved after reopening the application.

## What I Discovered During Testing

When I first ran my new unit tests, seven tests passed and one failed. The failing test checked whether a food name containing only spaces would be rejected.

I corrected the validation logic and ran the tests again. All 15 tests passed.

This showed me that writing additional tests can help identify weaknesses that were not covered by my previous tests.

## Coverage Results

My coverage report showed the following results:

| File | Coverage |
|---|---:|
| `app.py` | 89% |
| `database.py` | 100% |
| `domain.py` | 100% |
| `services.py` | 100% |
| **Total** | **94%** |

I did not try to reach 100% coverage because having high coverage does not necessarily mean that the tests can detect every bug.

## Bug Injection

I intentionally changed one line in `domain.py`.

Original code:

`if self.storage_location not in ("Fridge", "Pantry"):`

Faulty code:

`if self.storage_location not in ("Fridge", "Pantry "):`

The extra space caused the application to reject Pantry as a valid storage location.

I ran the test suite with the intentional bug, saved the results, restored the original code, and ran the tests again.

I chose this bug because it affects something a user would care about without breaking the entire application.

## What I Did Myself

AI helped me with explanations, code examples, and suggestions for testing. I was responsible for updating the project files, running the tests, checking the results, introducing the intentional bug, restoring the code, and collecting the evidence.

## Final Result

My application now has acceptance tests, unit tests, and a coverage report. The bug-injection demonstration helped me understand why it is important to test whether a suite can detect incorrect behavior instead of only looking at coverage percentages.