# Smart Expense Tracker API

## Description
A REST API built using FastAPI to manage daily expenses.

## Features
- Add Expense
- View All Expenses
- Filter by Category
- Calculate Total Expenses
- Summary by Category
- Delete Expense

## Technologies
- Python
- FastAPI
- Pydantic

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

## API Endpoints

GET /

POST /expenses

GET /expenses

GET /expenses/category/{category}

GET /expenses/total

GET /summary

DELETE /expenses/{expense_id}