from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from .api import router as expense_router

app = FastAPI(title="Smart Expense Tracker")
app.include_router(expense_router, prefix="/api")

frontend_dir = Path(__file__).resolve().parent.parent / "frontend"
if frontend_dir.exists():
    app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")
