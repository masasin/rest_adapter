from json import JSONDecodeError
from typing import Optional

import loguru
import requests
import requests.packages
from loguru import logger

from the_cat_api.exceptions import TheCatApiException
from the_cat_api.models import Result

logger.remove()
logger.add(
    sys.stderr,
    serialize=False,
    format="{time} | {level} | {message} | {extra}",
)


class RestAdapter:
    def __init__(
        self,
        hostname: str,
        api_key: str = "",
        ver: str = "v1",
        ssl_verify: bool = True,
        class_logger: Optional[loguru.Logger] = None,
    ):
        self.url = f"https://{hostname}/{ver}/"
        self._api_key = api_key
        self._ssl_verify = ssl_verify
        if not ssl_verify:
            requests.packages.urllib3.disable_warnings()  # type: ignore[attr-defined]

        if class_logger is None:
            class_logger = logger.bind(class_=self.__class__.__name__)
        self._logger = class_logger

    def _do(
        self,
        http_method: str,
        endpoint: str,
        params: Optional[dict] = None,
        data: Optional[dict] = None,
    ) -> Result:
        full_url = self.url + endpoint
        headers = {"x-api-key": self._api_key}

        logger_context = dict(method=http_method, url=full_url, params=params)
        try:
            self._logger.debug("Sending request", **logger_context)
            response = requests.request(
                method=http_method,
                url=full_url,
                verify=self._ssl_verify,
                headers=headers,
                params=params,
                json=data,
            )
        except requests.exceptions.RequestException as e:
            self._logger.exception(e, **logger_context)
            raise TheCatApiException("Request failed") from e

        is_success = 200 <= response.status_code <= 299
        logger_context |= dict(
            success=is_success,
            status_code=response.status_code,
            reason=response.text,
        )

        if not is_success:
            self._logger.error("Request failed", **logger_context)
            raise TheCatApiException(response.text)

        try:
            data_out = response.json()
        except (ValueError, JSONDecodeError) as e:
            self._logger.exception(e, **logger_context)
            raise TheCatApiException("Bad JSON in response") from e

        self._logger.debug("Request successful", **logger_context)
        return Result(
            status_code=response.status_code,
            message=response.reason,
            data=data_out,
        )

    def get(self, endpoint: str, params: Optional[dict] = None) -> Result:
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
    ) -> Result:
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
    ) -> Result:
        return self._do(
            http_method="DELETE",
            endpoint=endpoint,
            params=params,
            data=data,
        )
