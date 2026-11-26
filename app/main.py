"""HTTP routes for the Mini Drama API."""

from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException, Query, status

from app.models import Drama, DramaCreate, Episode, EpisodeCreate

app = FastAPI(
    title="Mini Drama API",
    description="A learning project for cataloging mini drama video links.",
    version="0.1.0",
)

# This temporary store makes the first API easy to understand. It resets on restart.
dramas: dict[UUID, Drama] = {}
episodes: dict[UUID, Episode] = {}


def provider_for(url: str) -> str:
    """Return the provider name for a URL already validated by DramaCreate."""
    host = url.split("/", maxsplit=3)[2].lower().removeprefix("www.")
    return "dailymotion" if host in {"dailymotion.com", "dai.ly"} else "youtube"


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    """A simple endpoint for checking that the API is running."""
    return {"status": "ok"}


@app.post("/dramas", response_model=Drama, status_code=status.HTTP_201_CREATED, tags=["dramas"])
def create_drama(payload: DramaCreate) -> Drama:
    """Add a link and its basic metadata to the catalog."""
    drama = Drama(
        id=uuid4(),
        title=payload.title.strip(),
        description=payload.description,
        url=payload.url,
        provider=provider_for(str(payload.url)),
    )
    dramas[drama.id] = drama
    return drama


@app.get("/dramas", response_model=list[Drama], tags=["dramas"])
def list_dramas() -> list[Drama]:
    """Return every drama currently in the catalog."""
    return list(dramas.values())


@app.get("/dramas/{drama_id}", response_model=Drama, tags=["dramas"])
def get_drama(drama_id: UUID) -> Drama:
    """Look up one drama by its ID."""
    drama = dramas.get(drama_id)
    if drama is None:
        raise HTTPException(status_code=404, detail="Drama not found")
    return drama


@app.delete("/dramas/{drama_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["dramas"])
def delete_drama(drama_id: UUID) -> None:
    """Remove one drama from the catalog."""
    if dramas.pop(drama_id, None) is None:
        raise HTTPException(status_code=404, detail="Drama not found")


@app.post("/episodes", response_model=Episode, status_code=status.HTTP_201_CREATED, tags=["episodes"])
def create_episode(payload: EpisodeCreate) -> Episode:
    """Add an episode link and its metadata to the catalog."""
    episode = Episode(
        id=uuid4(),
        title=payload.title.strip(),
        series_title=payload.series_title.strip(),
        episode_number=payload.episode_number,
        description=payload.description,
        url=payload.url,
        provider=provider_for(str(payload.url)),
    )
    episodes[episode.id] = episode
    return episode


@app.get("/episodes", response_model=list[Episode], tags=["episodes"])
def browse_episodes(
    q: str | None = Query(default=None, description="Search episode and series titles"),
    provider: str | None = Query(default=None, pattern="^(youtube|dailymotion)$"),
) -> list[Episode]:
    """Browse episodes, optionally searching titles or filtering by provider."""
    results = list(episodes.values())
    if q:
        search_text = q.strip().casefold()
        results = [
            episode
            for episode in results
            if search_text in episode.title.casefold()
            or search_text in episode.series_title.casefold()
        ]
    if provider:
        results = [episode for episode in results if episode.provider == provider]
    return results


@app.get("/episodes/{episode_id}", response_model=Episode, tags=["episodes"])
def get_episode(episode_id: UUID) -> Episode:
    """Look up one episode by its ID."""
    episode = episodes.get(episode_id)
    if episode is None:
        raise HTTPException(status_code=404, detail="Episode not found")
    return episode
