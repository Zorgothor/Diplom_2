from uuid import uuid4

from data.constants import (
    DEFAULT_USER_PASSWORD,
    USER_EMAIL_DOMAIN,
    USER_NAME_PREFIX,
)


def make_user() -> dict:
    """Возвращает данные нового уникального пользователя."""
    unique = uuid4().hex
    return {
        "email": f"qa_{unique}@{USER_EMAIL_DOMAIN}",
        "password": DEFAULT_USER_PASSWORD,
        "name": f"{USER_NAME_PREFIX} {unique[:8]}",
    }
