import pytest
from fastapi.testclient import TestClient

from expense_tracker.api import service
from expense_tracker.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_expenses() -> None:
    service.reset()


def test_add_and_list_expenses():
    response = client.post(
        "/api/expenses",
        json={
            "title": "Groceries",
            "amount": 25.5,
            "category": "Food",
            "date": "2026-08-01",
        },
    )
    assert response.status_code == 201

    response = client.get("/api/expenses")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == "Groceries"


def test_filter_and_summary():
    response = client.post(
        "/api/expenses",
        json={
            "title": "Groceries",
            "amount": 25.5,
            "category": "Food",
            "date": "2026-08-01",
        },
    )
    assert response.status_code == 201

    response = client.post(
        "/api/expenses",
        json={
            "title": "Train ticket",
            "amount": 10.0,
            "category": "Transport",
            "date": "2026-08-02",
        },
    )
    assert response.status_code == 201

    response = client.get("/api/expenses", params={"category": "Transport"})
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["category"] == "Transport"

    response = client.get("/api/expenses/summary")
    assert response.status_code == 200
    assert response.json()["total"] == 35.5


def test_delete_expense():
    response = client.post(
        "/api/expenses",
        json={
            "title": "Lunch",
            "amount": 12.0,
            "category": "Food",
            "date": "2026-08-01",
        },
    )
    assert response.status_code == 201

    expense_id = response.json()["id"]
    response = client.delete(f"/api/expenses/{expense_id}")
    assert response.status_code == 204

    response = client.delete(f"/api/expenses/{expense_id}")
    assert response.status_code == 404


def test_search_expenses():
    client.post(
        "/api/expenses",
        json={
            "title": "Groceries",
            "amount": 25.5,
            "category": "Food",
            "date": "2026-08-01",
        },
    )
    client.post(
        "/api/expenses",
        json={
            "title": "Train ticket",
            "amount": 10.0,
            "category": "Transport",
            "date": "2026-08-02",
        },
    )

    response = client.get("/api/expenses", params={"search": "train"})
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == "Train ticket"


def test_monthly_summary():
    client.post(
        "/api/expenses",
        json={
            "title": "Groceries",
            "amount": 25.5,
            "category": "Food",
            "date": "2026-08-01",
        },
    )
    client.post(
        "/api/expenses",
        json={
            "title": "Bus pass",
            "amount": 10.0,
            "category": "Transport",
            "date": "2026-08-15",
        },
    )
    client.post(
        "/api/expenses",
        json={
            "title": "Coffee",
            "amount": 5.0,
            "category": "Food",
            "date": "2026-07-20",
        },
    )

    response = client.get("/api/expenses/monthly-summary")
    assert response.status_code == 200
    data = {item["month"]: item["total"] for item in response.json()}
    assert data["2026-07"] == 5.0
    assert data["2026-08"] == 35.5
