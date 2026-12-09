import allure
import pytest

from utils.helpers import user_credentials


@allure.epic("Stellar Burgers API")
@allure.feature("Авторизация пользователя")
class TestLoginUser:
    @allure.story("Успешный вход")
    @allure.title("Вход под существующим пользователем")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_login_existing_user(self, api, registered_user):
        response = api.login(user_credentials(registered_user))

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert body["user"] == {
            "email": registered_user["email"],
            "name": registered_user["name"],
        }
        assert body["accessToken"].startswith("Bearer ")
        assert body["refreshToken"]

    @allure.story("Неверные учётные данные")
    @allure.title("Вход с неверными данными: {case}")
    @pytest.mark.parametrize(
        "case, wrong_email, wrong_password",
        [
            ("неверный логин", True, False),
            ("неверный пароль", False, True),
            ("неверные логин и пароль", True, True),
        ],
    )
    def test_login_with_invalid_credentials(
        self,
        api,
        registered_user,
        case,
        wrong_email,
        wrong_password,
    ):
        credentials = user_credentials(registered_user)
        if wrong_email:
            credentials["email"] = "wrong_user@example.com"
        if wrong_password:
            credentials["password"] = "wrong_password"

        response = api.login(credentials)

        assert response.status_code == 401
        assert response.json() == {
            "success": False,
            "message": "email or password are incorrect",
        }
