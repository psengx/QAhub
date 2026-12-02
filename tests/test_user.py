import allure
from api_testing.base_request import base_request

@allure.epic("Petstore API")
@allure.feature("User")
class TestUser:

    @allure.story("Создание пользователя")
    @allure.title("POST /user — создание пользователя")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_user(self, user_data):
        response = base_request.post("user", user_data)
        assert response.status_code == 200
        assert response.json()["message"] == str(user_data["id"])

        base_request.delete(
            "user", user_data["username"], expected_status=(200, 404)
        )

    @allure.story("Получение пользователя")
    @allure.title("GET /user/{username} — получение пользователя")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_user(self, created_user):
        response = base_request.get("user", created_user["username"])
        data = response.json()

        assert response.status_code == 200
        assert data["username"] == created_user["username"]
        assert data["email"] == created_user["email"]

    @allure.story("Обновление пользователя")
    @allure.title("PUT /user/{username} — обновление пользователя")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_update_user(self, created_user):
        updated_user = {
            **created_user,
            "firstName": "Updated",
            "email": "updated@example.com",
        }
        response = base_request.put(
            "user", created_user["username"], updated_user
        )
        assert response.status_code == 200

        check = base_request.get("user", created_user["username"]).json()
        assert check["firstName"] == "Updated"
        assert check["email"] == "updated@example.com"

    @allure.story("Удаление пользователя")
    @allure.title("DELETE /user/{username} — удаление пользователя")
    @allure.severity(allure.severity_level.NORMAL)
    def test_delete_user(self, created_user):
        response = base_request.delete("user", created_user["username"])
        assert response.status_code == 200

        base_request.get(
            "user", created_user["username"], expected_status=404
        )
