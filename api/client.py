import json
from typing import Optional

import allure
import requests

from api.data import BASE_URL, DEFAULT_BASE_URL


class StellarBurgersApi:
    """Тонкая обёртка над HTTP API Stellar Burgers."""

    def __init__(
        self,
        base_url: Optional[str] = None,
        timeout: int = 30,
    ) -> None:
        self.base_url = (base_url or BASE_URL or DEFAULT_BASE_URL).rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

    def _request(
        self,
        method: str,
        path: str,
        *,
        json_data: Optional[dict] = None,
        headers: Optional[dict] = None,
    ) -> requests.Response:
        url = f"{self.base_url}{path}"

        with allure.step(f"{method} {path}"):
            if json_data is not None:
                allure.attach(
                    json.dumps(json_data, ensure_ascii=False, indent=2),
                    name="Тело запроса",
                    attachment_type=allure.attachment_type.JSON,
                )

            response = self.session.request(
                method=method,
                url=url,
                json=json_data,
                headers=headers,
                timeout=self.timeout,
            )
            self._attach_response(response)

        return response

    @staticmethod
    def _attach_response(response: requests.Response) -> None:
        try:
            body = json.dumps(response.json(), ensure_ascii=False, indent=2)
            attachment_type = allure.attachment_type.JSON
        except ValueError:
            body = response.text
            attachment_type = allure.attachment_type.TEXT

        allure.attach(
            body,
            name=f"Ответ {response.status_code}",
            attachment_type=attachment_type,
        )

    def register(self, payload: dict) -> requests.Response:
        return self._request("POST", "/auth/register", json_data=payload)

    def login(self, payload: dict) -> requests.Response:
        return self._request("POST", "/auth/login", json_data=payload)

    def delete_user(self, access_token: str) -> requests.Response:
        return self._request(
            "DELETE",
            "/auth/user",
            headers={"Authorization": access_token},
        )

    def get_ingredients(self) -> requests.Response:
        return self._request("GET", "/ingredients")

    def create_order(
        self,
        payload: dict,
        access_token: Optional[str] = None,
    ) -> requests.Response:
        headers = (
            {"Authorization": access_token} if access_token is not None else None
        )
        return self._request(
            "POST",
            "/orders",
            json_data=payload,
            headers=headers,
        )
