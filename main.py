from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# In-memory list
expenses = []

class Expense(BaseModel):
    title: str
    amount: float

@app.post("/expenses")
def add_expense(expense: Expense):

    if expense.amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="Amount must be greater than 0"
        )

    expenses.append(expense)

    return {
        "message": "Expense added successfully",
        "expense": expense,
        "total_expenses": len(expenses)
    }
