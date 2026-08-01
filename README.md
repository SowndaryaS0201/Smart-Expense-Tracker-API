# Smart Expense Tracker

A layered FastAPI backend with a simple frontend for tracking personal expenses.

## Features
- Add an expense with id, title, amount, category, and date
- List all expenses
- Filter expenses by category
- Calculate total expenses overall and by category
- Delete an expense

## Project structure
- src/expense_tracker/: application layers (models, services, repositories, API routes)
- src/frontend/: simple static frontend
- tests/: API tests

## Installation
```bash
pip install -r requirements.txt
```

## Run the server
```bash
uvicorn expense_tracker.main:app --reload --host 0.0.0.0 --port 8000
```

## Run with Docker
```bash
docker build -t expense-tracker .
docker run -p 8000:8000 expense-tracker
```

## Run tests
```bash
pytest -q
```
