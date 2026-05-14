import json
import tempfile
import pytest
from pathlib import Path
from proxy import RedditProxy


def test_fetch_subreddit():
    """Test fetching a subreddit's .json endpoint."""
    proxy = RedditProxy()
    data = proxy.fetch("coolgithubprojects", limit=1, mock=True)
    assert "data" in data
    assert "children" in data["data"]
    assert len(data["data"]["children"]) == 1


def test_flatten():
    """Test flattening Reddit's nested JSON."""
    proxy = RedditProxy()
    mock_data = {
        "data": {
            "children": [
                {
                    "data": {
                        "id": "1",
                        "title": "Test Post",
                        "url": "https://example.com",
                        "score": 100,
                        "author": "test_user",
                        "created_utc": 1234567890,
                        "num_comments": 10,
                        "subreddit": "coolgithubprojects",
                    }
                }
            ]
        }
    }
    flattened = proxy.flatten(mock_data)
    assert len(flattened) == 1
    assert flattened[0]["title"] == "Test Post"


def test_cache():
    """Test SQLite caching."""
    with tempfile.NamedTemporaryFile(suffix=".sqlite", delete=False) as f:
        proxy = RedditProxy()
        proxy.cache_db = Path(f.name)
        proxy._init_cache()
        
        # Set and get cache
        url = "https://www.reddit.com/r/coolgithubprojects.json?limit=1"
        response = '{"data": {"children": []}}'
        proxy._set_cached(url, response)
        cached = proxy._get_cached(url)
        assert cached == response
        Path(f.name).unlink()