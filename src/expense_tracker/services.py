from datetime import date
from typing import List, Optional

from .models import Expense, ExpenseCreate
from .repositories import ExpenseRepository


class ExpenseService:
    def __init__(self, repository: Optional[ExpenseRepository] = None) -> None:
        self.repository = repository or ExpenseRepository()

    def add_expense(self, payload: ExpenseCreate) -> Expense:
        return self.repository.add(payload.title, payload.amount, payload.category, payload.date)

    def list_expenses(self, category: Optional[str] = None, search: Optional[str] = None) -> List[Expense]:
        if category and search:
            expenses = self.repository.filter_by_category(category)
            return [expense for expense in expenses if search.lower().strip() in expense.title.lower() or search.lower().strip() in expense.category.lower()]
        if category:
            return self.repository.filter_by_category(category)
        if search:
            return self.repository.search(search)
        return self.repository.list_all()

    def total_expenses(self, category: Optional[str] = None) -> float:
        if category:
            return self.repository.total_amount_by_category(category)
        return self.repository.total_amount()

    def delete_expense(self, expense_id: int) -> bool:
        return self.repository.delete(expense_id)

    def monthly_summary(self) -> list[dict[str, float | str]]:
        return self.repository.monthly_summary()

    def reset(self) -> None:
        self.repository.clear()
