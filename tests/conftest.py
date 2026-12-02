from datetime import datetime, timezone
from uuid import uuid4
import pytest
from api_testing.base_request import base_request
from api_testing.models import Order, User

@pytest.fixture
def user_data():
    suffix = uuid4().hex[:10]
    user = User(
        id=int(uuid4().int % 2_000_000_000),
        username=f"qa_{suffix}",
        firstName="Test",
        lastName="User",
        email=f"qa_{suffix}@example.com",
        password="test_password",
        phone="1234567890",
        userStatus=1,
    )
    return user.model_dump(mode="json")


@pytest.fixture
def created_user(user_data):
    base_request.post("user", user_data)
    yield user_data
    base_request.delete("user", user_data["username"], expected_status=(200, 404))


@pytest.fixture
def order_data():
    order = Order(
        id=int(uuid4().int % 2_000_000_000),
        petId=1,
        quantity=1,
        shipDate=datetime.now(timezone.utc),
        status="placed",
        complete=True,
    )
    return order.model_dump(mode="json")


@pytest.fixture
def created_order(order_data):
    base_request.post("store/order", order_data)
    yield order_data
    base_request.delete(
        "store/order", order_data["id"], expected_status=(200, 404)
    )
