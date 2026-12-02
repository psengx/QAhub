from datetime import datetime, timezone
from uuid import uuid4

import pytest

from api_testing.base_request import base_request


@pytest.fixture
def user_data():
    unique = uuid4().hex[:10]
    return {
        "id": int(unique, 16) % 2_000_000_000,
        "username": f"test_user_{unique}",
        "firstName": "Test",
        "lastName": "User",
        "email": f"test_{unique}@example.com",
        "password": "test_password_123",
        "phone": "1234567890",
        "userStatus": 1
    }


@pytest.fixture
def created_user(user_data):
    response = base_request.post("user", user_data)
    assert response.status_code == 200
    yield user_data
    # Очистка после теста. Ошибка очистки не должна скрывать результат теста.
    base_request.delete(
        "user", user_data["username"], expected_status=(200, 404)
    )


@pytest.fixture
def order_data():
    unique_id = int(uuid4().hex[:8], 16)
    ship_date = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
    return {
        "id": unique_id,
        "petId": 1,
        "quantity": 1,
        "shipDate": ship_date,
        "status": "placed",
        "complete": True
    }


@pytest.fixture
def created_order(order_data):
    response = base_request.post("store/order", order_data)
    assert response.status_code == 200
    yield order_data
    # DELETE может вернуть ошибку, если тест уже удалил заказ.
    base_request.delete(
        "store/order", order_data["id"], expected_status=(200, 404)
    )
