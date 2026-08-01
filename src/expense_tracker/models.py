from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Expense:
    id: int
    title: str
    amount: float
    category: str
    date: date


@dataclass
class ExpenseCreate:
    title: str
    amount: float
    category: str
    date: date


@dataclass
class ExpenseUpdate:
    title: Optional[str] = None
    amount: Optional[float] = None
    category: Optional[str] = None
    date: Optional[date] = None
