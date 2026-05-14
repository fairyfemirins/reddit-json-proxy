#!/usr/bin/env python3
"""
reddit-json-proxy: A CLI tool and HTTP proxy for Reddit's .json endpoints.
Usage:
  python3 proxy.py --subreddit coolgithubprojects --limit 10
  python3 proxy.py --serve  # Start HTTP proxy on :5000
"""

import argparse
import json
import sqlite3
import time
from pathlib import Path
from typing import Dict, List, Optional
import requests
from flask import Flask, jsonify, request


class RedditProxy:
    """Core proxy class for Reddit's .json endpoints."""

    def __init__(self):
        self.cache_db = Path("~/.reddit_proxy_cache.sqlite").expanduser()
        self._init_cache()

    def _init_cache(self):
        """Initialize SQLite cache."""
        conn = sqlite3.connect(self.cache_db)
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS cache (
                url TEXT PRIMARY KEY,
                response TEXT,
                timestamp INTEGER
            )
            """
        )
        conn.commit()
        conn.close()

    def _get_cached(self, url: str) -> Optional[str]:
        """Get cached response for a URL."""
        conn = sqlite3.connect(self.cache_db)
        cursor = conn.cursor()
        cursor.execute("SELECT response FROM cache WHERE url = ?", (url,))
        result = cursor.fetchone()
        conn.close()
        return result[0] if result else None

    def _set_cached(self, url: str, response: str):
        """Cache a response for a URL."""
        conn = sqlite3.connect(self.cache_db)
        conn.execute(
            "INSERT OR REPLACE INTO cache (url, response, timestamp) VALUES (?, ?, ?)",
            (url, response, int(time.time())),
        )
        conn.commit()
        conn.close()

    def fetch(self, subreddit: str, limit: int = 10, mock: bool = False) -> Dict:
        """Fetch posts from a subreddit's .json endpoint."""
        if mock:
            return {
                "data": {
                    "children": [
                        {
                            "data": {
                                "id": "mock1",
                                "title": "Mock Post",
                                "url": "https://example.com",
                                "score": 100,
                                "author": "mock_user",
                                "created_utc": 1234567890,
                                "num_comments": 10,
                                "subreddit": subreddit,
                            }
                        }
                    ]
                }
            }

        url = f"https://www.reddit.com/r/{subreddit}.json?limit={limit}"
        cached = self._get_cached(url)
        if cached:
            return json.loads(cached)

        headers = {"User-Agent": "reddit-json-proxy/0.1"}
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        self._set_cached(url, json.dumps(data))
        return data

    def flatten(self, data: Dict) -> List[Dict]:
        """Flatten Reddit's nested JSON into a tabular format."""
        posts = []
        for child in data["data"]["children"]:
            post = child["data"]
            flattened = {
                "id": post["id"],
                "title": post["title"],
                "url": post["url"],
                "score": post["score"],
                "author": post["author"],
                "created_utc": post["created_utc"],
                "num_comments": post["num_comments"],
                "subreddit": post["subreddit"],
            }
            posts.append(flattened)
        return posts


def main():
    parser = argparse.ArgumentParser(description="Proxy for Reddit's .json endpoints.")
    parser.add_argument("--subreddit", help="Subreddit to fetch (e.g., 'coolgithubprojects')")
    parser.add_argument("--limit", type=int, default=10, help="Number of posts to fetch")
    parser.add_argument("--mock", action="store_true", help="Use mock data (for testing)")
    parser.add_argument("--serve", action="store_true", help="Start HTTP proxy on :5000")
    args = parser.parse_args()

    proxy = RedditProxy()

    if args.serve:
        app = Flask(__name__)

        @app.route("/r/<subreddit>")
        def get_subreddit(subreddit):
            limit = request.args.get("limit", default=10, type=int)
            mock = request.args.get("mock", default=False, type=bool)
            data = proxy.fetch(subreddit, limit, mock)
            flattened = proxy.flatten(data)
            return jsonify(flattened)

        app.run(host="0.0.0.0", port=5000)
    elif args.subreddit:
        data = proxy.fetch(args.subreddit, args.limit, args.mock)
        flattened = proxy.flatten(data)
        print(json.dumps(flattened, indent=2))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()