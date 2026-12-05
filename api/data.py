import os
from uuid import uuid4

DEFAULT_BASE_URL = "https://stellarburgers.education-services.ru/api"

BASE_URL = os.getenv("STELLAR_BURGERS_API_URL", DEFAULT_BASE_URL)


def make_user() -> dict:
    """Возвращает данные нового уникального пользователя."""
    unique = uuid4().hex
    return {
        "email": f"qa_{unique}@example.com",
        "password": "password123",
        "name": f"QA User {unique[:8]}",
    }


def user_credentials(user: dict) -> dict:
    """Оставляет в данных пользователя только поля для регистрации/логина."""
    return {field: user[field] for field in ("email", "password", "name")}
