"""Data models used by the API."""

from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field, HttpUrl, field_validator


class DramaCreate(BaseModel):
    """Fields a client sends when adding a drama to the catalog."""

    title: str = Field(min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=2000)
    url: HttpUrl

    @field_validator("url")
    @classmethod
    def supported_video_site(cls, value: HttpUrl) -> HttpUrl:
        host = value.host.lower().removeprefix("www.")
        if host not in {"youtube.com", "m.youtube.com", "youtu.be", "dailymotion.com", "dai.ly"}:
            raise ValueError("URL must point to YouTube or Dailymotion")
        return value


class Drama(DramaCreate):
    """A catalog entry returned by the API."""

    id: UUID
    provider: Literal["youtube", "dailymotion"]


class EpisodeCreate(BaseModel):
    """Fields a client sends when adding an episode to the catalog."""

    title: str = Field(min_length=1, max_length=200)
    series_title: str = Field(min_length=1, max_length=200)
    episode_number: int | None = Field(default=None, ge=1)
    description: str | None = Field(default=None, max_length=2000)
    url: HttpUrl

    @field_validator("url")
    @classmethod
    def supported_video_site(cls, value: HttpUrl) -> HttpUrl:
        host = value.host.lower().removeprefix("www.")
        if host not in {"youtube.com", "m.youtube.com", "youtu.be", "dailymotion.com", "dai.ly"}:
            raise ValueError("URL must point to YouTube or Dailymotion")
        return value


class Episode(EpisodeCreate):
    """An episode entry returned by the API."""

    id: UUID
    provider: Literal["youtube", "dailymotion"]
