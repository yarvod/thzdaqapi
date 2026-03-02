from __future__ import annotations

import logging
from typing import Any

import requests
from requests import RequestException

logger = logging.getLogger(__name__)


class HttpAdapter:
    """HTTP JSON adapter used by REST-like devices."""

    schema = "http://"

    def __init__(
        self,
        host: str,
        port: int | None = None,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.host = host
        self.url = self.schema + self.host
        if port is not None:
            self.url += f":{port}"
        self.headers = {"Content-Type": "application/json"}
        self.timeout = float(kwargs.get("timeout", 10))

    def post(self, url: str, data: dict[str, Any] | None = None) -> tuple[int, dict[str, Any]]:
        full_url = self.url + url
        try:
            response = requests.post(
                full_url,
                json=data,
                headers=self.headers,
                timeout=self.timeout,
            )
        except (TimeoutError, RequestException) as exc:
            return 400, {"error": str(exc)}

        try:
            response_dict = response.json()
        except ValueError:
            logger.error("[%s.post] Json Decode Error", self.__class__.__name__)
            return response.status_code, {"error": "Json Decode error"}
        return response.status_code, response_dict

    def get(self, url: str, params: dict[str, Any] | None = None) -> tuple[int, dict[str, Any]]:
        full_url = self.url + url
        try:
            response = requests.get(
                full_url,
                params=params,
                headers=self.headers,
                timeout=self.timeout,
            )
        except (TimeoutError, RequestException) as exc:
            return 400, {"error": str(exc)}

        try:
            response_dict = response.json()
        except ValueError:
            logger.error("[%s.get] Json Decode Error", self.__class__.__name__)
            return response.status_code, {"error": "Json Decode error"}
        return response.status_code, response_dict

    def close(self) -> None:
        return
