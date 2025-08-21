from loguru import logger

from the_cat_api.exceptions import TheCatApiException
from the_cat_api.models import ImageShort
from the_cat_api.rest_adapter import RestAdapter


class TheCatApi:
    def __init__(
        self,
        hostname: str = "api.thecatapi.com",
        ver: str = "v1",
        api_key: str = "",
        ssl_verify: bool = True,
        class_logger=None,
    ):
        self._rest_adapter = RestAdapter(
            hostname=hostname,
            ver=ver,
            api_key=api_key,
            ssl_verify=ssl_verify,
            class_logger=class_logger,
        )

    def get_kitty(self) -> ImageShort:
        result = self._rest_adapter.get(endpoint="images/search")
        kitty_img = ImageShort(**result.data[0])
        return kitty_img
