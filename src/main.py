from fastapi import FastAPI
from pydantic import BaseModel,Field
from typing import List

app = FastAPI()

expenses = []

class Expense(BaseModel):
    id: int
    title: str
    amount: float = Field(gt=0)
    category: str
    date: str

@app.get("/")
def home():
    return{"message": "smart Expense Tracker API is running!"}

@app.post("/expenses")
def add_expense(expense: Expense):
    for e in expenses:
        if e.id == expense.id:
            return {"nessage": "Expense ID already exists"}

    expenses.append(expense)
    return{
        "message": "Expense added successfully",
        "expense": expense
    }

@app.get("/expenses")
def get_expenses():
    return expenses

@app.get("/expenses/category/{category}")
def get_expenses_by_category(category:str):
    result = []
    for expense in expenses :
        print("Expense category:",expense.category)
        if expense.category.lower() == category.lower():
            result.append(expense)


    return {"category": category,
            "expenses": result
    }

@app.get("/expenses/total")
def get_total():
    total = 0

    for expense in expenses:
        total += expense.amount

    return{
        "total_expenses":total
    }

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    for i, expense in enumerate(expenses):
        if expense.id == expense_id:
            deleted_expense = expenses.pop(i)
            return {
                "message": "Expense deleted successfully",
                "deleted_expense": deleted_expense
            }

    return {
        "message": "Expense not found"
    }

@app.get("/summary")
def get_summary():
    overall_total = 0
    category_totals = {}

    for expense in expenses:
        overall_total += expense.amount

        if expense.category in category_totals:
            category_totals[expense.category] += expense.amount
        else:
            category_totals[expense.category] = expense.amount

    return {
        "overall_total": overall_total,
        "category_totals": category_totals
    }