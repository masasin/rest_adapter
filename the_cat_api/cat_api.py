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
        return self.get_clowder_of_kitties(amount=1)[0]

    def get_clowder_of_kitties(self, amount: int = 1) -> list[ImageShort]:
        result = self._rest_adapter.get(endpoint=f"images/search?limit={amount}")
        kitty_image_list = [ImageShort(**d) for d in result.data]
        return kitty_image_list

    def fetch_image_data(self, image: ImageShort):
        image.data = self._rest_adapter.fetch_data(image.url)
