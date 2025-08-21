from pathlib import Path
from typing import Optional

from loguru import logger
from pydantic import BaseModel, ConfigDict, Field

from the_cat_api.exceptions import TheCatApiException


class Fact(BaseModel):
    id: str
    text: str
    language_code: str
    breed_id: str


class Weight(BaseModel):
    imperial: str
    metric: str


class Breed(BaseModel):
    id: str
    name: str
    alt_names: str = None
    reference_image_id: str = None
    cfa_url: str = None
    vetstreet_url: str = None
    vcahospitals_url: str = None
    wikipedia_url: str = None
    temperament: str = None
    origin: str = None
    country_code: str = None
    country_codes: str = None
    description: str = None
    life_span: str = None
    weight: Weight = None
    indoor: bool = None
    lap: bool = None
    adaptability: int = Field(default=None, ge=1, le=5)
    affection_level: int = Field(default=None, ge=1, le=5)
    child_friendly: int = Field(default=None, ge=1, le=5)
    cat_friendly: int = Field(default=None, ge=1, le=5)
    dog_friendly: int = Field(default=None, ge=1, le=5)
    stranger_friendly: int = Field(default=None, ge=1, le=5)
    energy_level: int = Field(default=None, ge=1, le=5)
    bidability: int = Field(default=None, ge=1, le=5)
    grooming: int = Field(default=None, ge=1, le=5)
    health_issues: int = Field(default=None, ge=1, le=5)
    intelligence: int = Field(default=None, ge=1, le=5)
    shedding_level: int = Field(default=None, ge=1, le=5)
    social_needs: int = Field(default=None, ge=1, le=5)
    vocalisation: int = Field(default=None, ge=1, le=5)
    experimental: bool = None
    hairless: bool = None
    natural: bool = None
    rare: bool = None
    rex: bool = None
    suppressed_tail: bool = None
    short_legs: bool = None
    hypoallergenic: bool = None

    model_config = ConfigDict(extra="forbid")


class Category(BaseModel):
    id: str
    name: str


class ImageShort(BaseModel):
    id: str
    url: str
    categories: list[Category] = []
    breeds: list[Breed] = []
    data: bytes = bytes()

    def save(
        self,
        path: Path = Path("~/Downloads").expanduser(),
        filename: Optional[str] = None,
    ):
        if not self.data:
            raise TheCatApiException("No data to save")
        try:
            save_file_name = (
                filename if filename is not None else self.url.split("/")[-1]
            )
            save_path = path / save_file_name
            path.mkdir(parents=True, exist_ok=True)
            with open(save_path, "wb") as f:
                f.write(self.data)
            logger.debug(f"Saved image to {save_path}")
        except Exception as e:
            logger.exception(e)
            raise TheCatApiException(e) from e


class ImageFull(ImageShort):
    created_at: str = None
    original_filename: str = None


class Result(BaseModel):
    status_code: int
    message: str
    data: list[dict] = []
