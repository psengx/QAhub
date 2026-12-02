from api_testing.base_request import base_request


def test_create_user(user_data):
    """POST /user — создание пользователя."""
    response = base_request.post("user", user_data)

    assert response.status_code == 200
    assert response.json()["message"] == str(user_data["id"])


def test_get_user(created_user):
    """GET /user/{username} — получение пользователя по имени."""
    response = base_request.get("user", created_user["username"])

    assert response.status_code == 200
    user = response.json()
    assert user["username"] == created_user["username"]
    assert user["email"] == created_user["email"]


def test_update_user(created_user):
    """PUT /user/{username} — обновление пользователя."""
    updated_user = created_user.copy()
    updated_user["firstName"] = "Updated"
    updated_user["email"] = "updated@example.com"

    response = base_request.put(
        "user", created_user["username"], updated_user
    )
    assert response.status_code == 200

    # Проверяем результат обновления отдельным GET.
    get_response = base_request.get("user", created_user["username"])
    assert get_response.status_code == 200
    assert get_response.json()["firstName"] == "Updated"
    assert get_response.json()["email"] == "updated@example.com"


def test_delete_user(created_user):
    """DELETE /user/{username} — удаление пользователя."""
    response = base_request.delete("user", created_user["username"])
    assert response.status_code == 200

    get_response = base_request.get(
        "user", created_user["username"], expected_status=404
    )
    assert get_response.status_code == 404
