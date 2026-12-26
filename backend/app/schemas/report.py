
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ReportCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)

    description: str = Field(min_length=5)

    category: str = Field(min_length=2, max_length=100)

    latitude: Optional[float] = Field(
        default=None,
        ge=-90,
        le=90
    )

    longitude: Optional[float] = Field(
        default=None,
        ge=-180,
        le=180
    )


class ReportResponse(BaseModel):
    id: int
    title: str
    description: str
    category: str
    latitude: Optional[float]
    longitude: Optional[float]
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
