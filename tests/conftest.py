import pytest

from api.client import StellarBurgersApi
from utils.generators import make_user


@pytest.fixture
def api() -> StellarBurgersApi:
    return StellarBurgersApi()


@pytest.fixture
def registered_user(api: StellarBurgersApi) -> dict:
    """Создаёт уникального пользователя и удаляет его после теста."""
    user = make_user()

    response = api.register(user)
    response.raise_for_status()
    body = response.json()

    user_with_tokens = {
        **user,
        "access_token": body["accessToken"],
        "refresh_token": body["refreshToken"],
    }

    yield user_with_tokens

    api.delete_user(body["accessToken"])


@pytest.fixture(scope="session")
def ingredient_ids() -> list[str]:
    """Возвращает по одному id булочки, соуса и начинки из API."""
    api = StellarBurgersApi()

    response = api.get_ingredients()
    response.raise_for_status()

    ingredients = response.json()["data"]
    ids_by_type: dict[str, str] = {}
    for ingredient in ingredients:
        ids_by_type.setdefault(ingredient["type"], ingredient["_id"])

    return [
        ids_by_type["bun"],
        ids_by_type["sauce"],
        ids_by_type["main"],
    ]
