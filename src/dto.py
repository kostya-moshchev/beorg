from typing import Any

from pydantic import BaseModel


class Metadata(BaseModel):
    timestamp: int

class Data(BaseModel):
    data: dict[str, Any]
    metadata: dict

