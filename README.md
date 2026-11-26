# Mini Drama API

A small Python project for learning REST APIs by building a catalog of mini dramas from YouTube and Dailymotion.

## What this first version does

- Accepts a mini drama entry with a title, optional description, and a YouTube or Dailymotion URL.
- Lists catalog entries and fetches one entry by its ID.
- Adds and browses episodes, with search and provider filters.
- Keeps data in memory while the server runs. Restarting the server clears it; SQLite is a good next lesson.
- Stores links and metadata only. It does not download or rehost video.

## Run it

Use Python 3.10 or newer. From this folder:

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000/docs> for the interactive API explorer. The server's health check is at <http://127.0.0.1:8000/health>.

## Try the API

In the docs page, use `POST /dramas` with:

```json
{
  "title": "A Short Drama",
  "description": "A sample entry",
  "url": "https://www.youtube.com/watch?v=abcdefghijk"
}
```

Then try `GET /dramas` and `GET /dramas/{drama_id}`. For episodes, `POST /episodes` accepts a title, series title, optional episode number, description, and video URL. Use `GET /episodes?q=love&provider=youtube` to search and filter. A Dailymotion URL is also accepted, for example `https://www.dailymotion.com/video/x123abc`.

## Learning path

1. Read `app/models.py`: request validation and the data shape.
2. Read `app/main.py`: routes, status codes, and the in-memory catalog.
3. Add pagination to episode browsing, then test search edge cases.
4. Replace the in-memory dictionaries with SQLite so entries survive restarts.
5. Add tests, then consider official provider APIs for importing public video metadata.

## API routes

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/health` | Check that the API is running |
| POST | `/dramas` | Add a drama link to the catalog |
| GET | `/dramas` | List catalog entries |
| GET | `/dramas/{drama_id}` | Fetch one catalog entry |
| DELETE | `/dramas/{drama_id}` | Remove an entry |
| POST | `/episodes` | Add an episode to the catalog |
| GET | `/episodes` | Browse episodes; optional `q` and `provider` filters |
| GET | `/episodes/{episode_id}` | Fetch one episode |
