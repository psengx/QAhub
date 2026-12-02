import allure
from api_testing.base_request import base_request

@allure.epic("Petstore API")
@allure.feature("Store")
class TestStore:

    @allure.story("Получение остатков")
    @allure.title("GET /store/inventory — получение inventory")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_inventory(self):
        response = base_request.get("store/inventory")
        assert response.status_code == 200
        assert isinstance(response.json(), dict)


    @allure.story("Создание заказа")
    @allure.title("POST /store/order — создание заказа")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order(self, order_data):
        response = base_request.post("store/order", order_data)
        data = response.json()

        assert response.status_code == 200
        assert data["id"] == order_data["id"]
        assert data["petId"] == order_data["petId"]
        assert data["quantity"] == order_data["quantity"]

        base_request.delete(
            "store/order", order_data["id"], expected_status=(200, 404)
        )

    @allure.story("Получение заказа")
    @allure.title("GET /store/order/{orderId} — получение заказа")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_order(self, created_order):
        response = base_request.get("store/order", created_order["id"])
        data = response.json()

        assert response.status_code == 200
        assert data["id"] == created_order["id"]
        assert data["petId"] == created_order["petId"]

    @allure.story("Удаление заказа")
    @allure.title("DELETE /store/order/{orderId} — удаление заказа")
    @allure.severity(allure.severity_level.NORMAL)
    def test_delete_order(self, created_order):
        response = base_request.delete(
            "store/order", created_order["id"]
        )
        assert response.status_code == 200

        base_request.get(
            "store/order", created_order["id"], expected_status=404
        )