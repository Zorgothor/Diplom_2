import allure
import pytest

from utils.generators import make_user
from utils.helpers import user_credentials


@allure.epic("Stellar Burgers API")
@allure.feature("Создание пользователя")
class TestCreateUser:
    @allure.story("Уникальный пользователь")
    @allure.title("Создание уникального пользователя")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_create_unique_user(self, api):
        user = make_user()

        response = api.register(user)

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert body["user"] == {"email": user["email"], "name": user["name"]}
        assert body["accessToken"].startswith("Bearer ")
        assert body["refreshToken"]

        api.delete_user(body["accessToken"])

    @allure.story("Повторная регистрация")
    @allure.title("Создание пользователя, который уже зарегистрирован")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_already_registered_user(self, api, registered_user):
        response = api.register(user_credentials(registered_user))

        assert response.status_code == 403
        assert response.json() == {
            "success": False,
            "message": "User already exists",
        }

    @allure.story("Обязательные поля")
    @allure.title("Создание пользователя без обязательного поля: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field(self, api, missing_field):
        user = make_user()
        user.pop(missing_field)

        response = api.register(user)

        assert response.status_code == 403
        assert response.json() == {
            "success": False,
            "message": "Email, password and name are required fields",
        }
