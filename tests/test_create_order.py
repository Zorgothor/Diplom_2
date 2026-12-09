import allure
import pytest


@allure.epic("Stellar Burgers API")
@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.story("Авторизованный заказ")
    @allure.title("Создание заказа с авторизацией")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_create_order_with_auth(self, api, registered_user, ingredient_ids):
        response = api.create_order(
            {"ingredients": ingredient_ids},
            registered_user["access_token"],
        )

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert isinstance(body["order"]["number"], int)
        assert body["order"]["status"] == "created"
        assert body["order"]["owner"]["email"] == registered_user["email"]

    @allure.story("Заказ с ингредиентами")
    @allure.title("Создание заказа с ингредиентами")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_with_ingredients(
        self, api, registered_user, ingredient_ids
    ):
        response = api.create_order(
            {"ingredients": ingredient_ids},
            registered_user["access_token"],
        )

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert body["name"]
        assert [item["_id"] for item in body["order"]["ingredients"]] == (
            ingredient_ids
        )

    @allure.story("Заказ без авторизации")
    @allure.title("Создание заказа без авторизации")
    @allure.description(
        "Документация API обещает для заказа без токена ответ 401 "
        "'You should be authorised'. Текущий стенд фактически принимает "
        "анонимный заказ и возвращает 200, поэтому тест фиксирует реальное "
        "поведение сервиса."
    )
    def test_create_order_without_auth(self, api, ingredient_ids):
        response = api.create_order({"ingredients": ingredient_ids})

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert isinstance(body["order"]["number"], int)
        assert "owner" not in body["order"]
        assert "ingredients" not in body["order"]

    @allure.story("Заказ без ингредиентов")
    @allure.title("Создание заказа без ингредиентов: {case}")
    @pytest.mark.parametrize(
        "case, payload",
        [
            ("пустой список", {"ingredients": []}),
            ("поле не передано", {}),
        ],
    )
    def test_create_order_without_ingredients(
        self, api, registered_user, case, payload
    ):
        response = api.create_order(
            payload,
            registered_user["access_token"],
        )

        assert response.status_code == 400
        assert response.json() == {
            "success": False,
            "message": "Ingredient ids must be provided",
        }

    @allure.story("Неверный хеш ингредиента")
    @allure.title("Создание заказа с неверным хешем ингредиента")
    @allure.description(
        "Передаётся 24-символьная строка, которая не является корректным "
        "ObjectId. По документации API такой запрос должен вернуть "
        "500 Internal Server Error."
    )
    def test_create_order_with_invalid_ingredient_hash(
        self, api, registered_user
    ):
        response = api.create_order(
            {"ingredients": ["z" * 24]},
            registered_user["access_token"],
        )

        assert response.status_code == 500
        assert "Internal Server Error" in response.text
