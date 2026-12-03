# Prompt-and-Diff Log

## Prompts I Used

The following are summaries of the prompts and requests I used:

- Help me complete the M8 observability and runbook assignment.
- Help me implement structured logging in my existing Food Waste Reducer app.
- Help me add correlation IDs so that a single operation can be traced through the application.
- Update the logging implementation based on my existing service and database code.
- Help me collect sample structured logs.
- Help me write a runbook for a possible database failure.

## Changes I Made

| Area | Before M8 | After M8 | Reason |
|---|---|---|---|
| Logging | No structured application logs | JSON-formatted log records | Makes application activity easier to monitor |
| Correlation IDs | No operation identifiers | Unique operation IDs | Connects related log records |
| Application layer | No operation logging | Logs the start and outcome of an operation | Helps track user actions |
| Service layer | Validation without logging | Logs validation success and failure | Helps identify invalid input |
| Database layer | Database operations without logging | Logs successful saves and database errors | Helps diagnose storage problems |
| Error handling | No specific SQLite error handling in the UI | Displays a database error message | Gives users useful feedback |
| Documentation | No operational runbook | Runbook for a database lock | Helps someone else troubleshoot the application |

## Biggest Change

The biggest change was adding structured logging and correlation IDs throughout the application.

Each food-saving operation receives a unique operation ID that is passed through the application, service, and database layers. This makes it possible to follow an operation from beginning to end and identify where a problem occurred.

## What I Did Myself

- Provided my existing application code to ChatGPT.
- Applied the suggested logging changes to my project.
- Ran the existing tests to check the application.
- Manually tested successful and unsuccessful food-saving operations.
- Collected structured log records from my application.
- Added the runbook to my project.
- Generated the Git diff to document the changes.

ChatGPT helped me develop the logging code, plan the testing process, and draft the runbook. I applied the changes and carried out the testing in my own development environment.

## Diff Evidence

The changes are documented in `M8/logging-diff.txt`.

The structured log records are included in `M8/sample-logs.jsonl`.

The operational runbook is included in `M8/runbook.md`.

## Final Result

The Food Waste Reducer now includes structured JSON logging with consistent fields and correlation IDs. These changes make it easier to monitor application activity, trace individual operations, and identify failures.

The runbook provides instructions that another person can follow to diagnose and resolve a possible database lock without needing my assistance.