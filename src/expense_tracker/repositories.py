from __future__ import annotations

from datetime import date
from typing import Dict, List, Optional

from .models import Expense


class ExpenseRepository:
    def __init__(self) -> None:
        self._expenses: Dict[int, Expense] = {}
        self._next_id = 1

    def add(self, title: str, amount: float, category: str, expense_date: date) -> Expense:
        expense = Expense(
            id=self._next_id,
            title=title,
            amount=amount,
            category=category,
            date=expense_date,
        )
        self._expenses[expense.id] = expense
        self._next_id += 1
        return expense

    def list_all(self) -> List[Expense]:
        return list(self._expenses.values())

    def filter_by_category(self, category: str) -> List[Expense]:
        return [expense for expense in self._expenses.values() if expense.category.lower() == category.lower()]

    def search(self, query: str) -> List[Expense]:
        normalized_query = query.lower().strip()
        if not normalized_query:
            return self.list_all()
        return [
            expense
            for expense in self._expenses.values()
            if normalized_query in expense.title.lower() or normalized_query in expense.category.lower()
        ]

    def get_by_id(self, expense_id: int) -> Optional[Expense]:
        return self._expenses.get(expense_id)

    def delete(self, expense_id: int) -> bool:
        if expense_id in self._expenses:
            del self._expenses[expense_id]
            return True
        return False

    def clear(self) -> None:
        self._expenses.clear()
        self._next_id = 1

    def total_amount(self) -> float:
        return sum(expense.amount for expense in self._expenses.values())

    def total_amount_by_category(self, category: str) -> float:
        return sum(expense.amount for expense in self.filter_by_category(category))

    def monthly_summary(self) -> List[dict[str, float | str]]:
        monthly_totals: dict[str, float] = {}
        for expense in self._expenses.values():
            month_key = expense.date.strftime("%Y-%m")
            monthly_totals[month_key] = monthly_totals.get(month_key, 0.0) + expense.amount

        return [
            {"month": month, "total": total}
            for month, total in sorted(monthly_totals.items())
        ]
