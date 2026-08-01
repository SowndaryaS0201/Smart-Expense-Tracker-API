from typing import Optional

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field
from datetime import date

from .models import Expense, ExpenseCreate
from .services import ExpenseService

router = APIRouter()
service = ExpenseService()


class ExpenseRequest(BaseModel):
    title: str = Field(..., min_length=1)
    amount: float = Field(..., gt=0)
    category: str = Field(..., min_length=1)
    date: date


class ExpenseResponse(BaseModel):
    id: int
    title: str
    amount: float
    category: str
    date: date


@router.post("/expenses", response_model=ExpenseResponse, status_code=201)
def add_expense(payload: ExpenseRequest) -> ExpenseResponse:
    expense = service.add_expense(ExpenseCreate(**payload.model_dump()))
    return ExpenseResponse(**expense.__dict__)


@router.get("/expenses", response_model=list[ExpenseResponse])
def list_expenses(
    category: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
) -> list[ExpenseResponse]:
    expenses = service.list_expenses(category=category, search=search)
    return [ExpenseResponse(**expense.__dict__) for expense in expenses]


@router.get("/expenses/summary")
def expense_summary(category: Optional[str] = Query(None)) -> dict[str, float]:
    return {"total": service.total_expenses(category)}


@router.get("/expenses/monthly-summary")
def monthly_summary() -> list[dict[str, float | str]]:
    return service.monthly_summary()


@router.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: int) -> None:
    deleted = service.delete_expense(expense_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Expense not found")
