def user_credentials(user: dict) -> dict:
    """Оставляет в данных пользователя только поля для регистрации/логина."""
    return {field: user[field] for field in ("email", "password", "name")}
