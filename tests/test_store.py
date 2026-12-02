from api_testing.base_request import base_request


def test_get_inventory():
    """GET /store/inventory — получение инвентаря по статусам."""
    response = base_request.get("store/inventory")

    assert response.status_code == 200
    assert isinstance(response.json(), dict)


def test_create_order(order_data):
    """POST /store/order — создание заказа."""
    response = base_request.post("store/order", order_data)

    assert response.status_code == 200
    order = response.json()
    assert order["id"] == order_data["id"]
    assert order["petId"] == order_data["petId"]
    assert order["quantity"] == order_data["quantity"]


def test_get_order(created_order):
    """GET /store/order/{orderId} — получение заказа по ID."""
    response = base_request.get("store/order", created_order["id"])

    assert response.status_code == 200
    order = response.json()
    assert order["id"] == created_order["id"]
    assert order["petId"] == created_order["petId"]


def test_delete_order(created_order):
    """DELETE /store/order/{orderId} — удаление заказа."""
    response = base_request.delete("store/order", created_order["id"])
    assert response.status_code == 200

    get_response = base_request.get(
        "store/order", created_order["id"], expected_status=404
    )
    assert get_response.status_code == 404
