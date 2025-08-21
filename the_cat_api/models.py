from pydantic import BaseModel


class Result(BaseModel):
    status_code: int
    message: str
    data: list[dict] = []
