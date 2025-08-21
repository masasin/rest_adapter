from typing import Optional

import requests
import requests.packages


class RestAdapter:
    def __init__(
        self, hostname: str, api_key: str = "", ver: str = "v1", ssl_verify: bool = True
    ):
        self.url = f"https://{hostname}/{ver}/"
        self._api_key = api_key
        self._ssl_verify = ssl_verify
        if not ssl_verify:
            requests.packages.urllib3.disable_warnings()  # type: ignore[attr-defined]

    def _do(
        self,
        http_method: str,
        endpoint: str,
        params: Optional[dict] = None,
        data: Optional[dict] = None,
    ) -> list[dict]:
        full_url = self.url + endpoint
        headers = {"x-api-key": self._api_key}

        response = requests.request(
            method=http_method,
            url=full_url,
            verify=self._ssl_verify,
            headers=headers,
            params=params,
            json=data,
        )

        if 200 <= response.status_code <= 299:
            return response.json()
        else:
            raise ValueError(response.text)

    def get(self, endpoint: str, params: Optional[dict] = None) -> list[dict]:
        return self._do(
            http_method="GET",
            endpoint=endpoint,
            params=params,
        )

    def post(
        self,
        endpoint: str,
        params: Optional[dict] = None,
        data: Optional[dict] = None,
    ) -> list[dict]:
        return self._do(
            http_method="POST",
            endpoint=endpoint,
            params=params,
            data=data,
        )

    def delete(
        self,
        endpoint: str,
        params: Optional[dict] = None,
        data: Optional[dict] = None,
    ) -> list[dict]:
        return self._do(
            http_method="DELETE",
            endpoint=endpoint,
            params=params,
            data=data,
        )
