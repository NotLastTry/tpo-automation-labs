"""Автотесты REST API, повторяющие проверки коллекции Postman."""

from __future__ import annotations

import os

import pytest
import requests

BASE_URL = os.getenv("BASE_URL", "https://jsonplaceholder.typicode.com").rstrip("/")
TIMEOUT = 15

EXISTING_USER = {
    "id": 1,
    "name": "Leanne Graham",
    "username": "Bret",
    "email": "Sincere@april.biz",
    "address": {
        "street": "Kulas Light",
        "suite": "Apt. 556",
        "city": "Gwenborough",
        "zipcode": "92998-3874",
    },
    "company": {
        "name": "Romaguera-Crona",
    },
}

NEW_USER = {
    "name": "Анна Нагорнова",
    "username": "anna",
    "email": "anna@example.ru",
    "userId": 1,
}

UPDATED_USER = {
    "id": 1,
    "name": "Анна Нагорнова",
    "username": "anna",
    "email": "anna.new@example.ru",
    "userId": 1,
}


@pytest.fixture(scope="module")
def api():
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})
    yield session
    session.close()


def test_get_user_returns_200_and_expected_profile(api):
    response = api.get(f"{BASE_URL}/users/1", timeout=TIMEOUT)

    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("application/json")

    user = response.json()
    assert user["id"] == EXISTING_USER["id"]
    assert user["name"] == EXISTING_USER["name"]
    assert user["username"] == EXISTING_USER["username"]
    assert user["email"] == EXISTING_USER["email"]
    assert user["address"]["city"] == EXISTING_USER["address"]["city"]
    assert user["company"]["name"] == EXISTING_USER["company"]["name"]


def test_post_user_returns_201_and_created_resource(api):
    response = api.post(f"{BASE_URL}/users", json=NEW_USER, timeout=TIMEOUT)

    assert response.status_code == 201
    created = response.json()
    assert created["id"] == 11
    assert created["name"] == NEW_USER["name"]
    assert created["username"] == NEW_USER["username"]
    assert created["email"] == NEW_USER["email"]
    assert created["userId"] == NEW_USER["userId"]


def test_put_user_returns_200_and_updated_resource(api):
    response = api.put(f"{BASE_URL}/users/1", json=UPDATED_USER, timeout=TIMEOUT)

    assert response.status_code == 200
    updated = response.json()
    assert updated["id"] == 1
    assert updated["name"] == UPDATED_USER["name"]
    assert updated["email"] == UPDATED_USER["email"]
    assert updated["username"] == UPDATED_USER["username"]
    assert updated["userId"] == UPDATED_USER["userId"]


def test_get_missing_user_returns_404(api):
    """Дополнительная негативная проверка: несуществующий ресурс."""
    response = api.get(f"{BASE_URL}/users/999999", timeout=TIMEOUT)

    assert response.status_code == 404
    assert response.json() == {}
