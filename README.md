# reddit-json-proxy

## Overview
`reddit-json-proxy` is a CLI tool and HTTP proxy for Reddit's `.json` endpoints. It bypasses Cloudflare restrictions, caches responses, and flattens nested JSON for analysis.

## Features
- **Proxy requests** to Reddit’s `.json` endpoints (e.g., `https://www.reddit.com/r/subreddit.json`).
- **Cache responses** (SQLite) to reduce rate-limiting.
- **Flatten JSON** for easier analysis (e.g., `pandas`).
- **Mock mode** for local testing (avoids 403 errors).
- **HTTP proxy** mode (Flask) for programmatic access.

## Tech Stack
- Language: Python 3.10+
- Libraries: `requests`, `Flask`, `pandas`, `sqlite3`

## Installation
```bash
git clone https://github.com/femirins/reddit-json-proxy.git
cd reddit-json-proxy
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage
### CLI Mode
```bash
# Fetch posts from a subreddit (mock mode)
python3 proxy.py --subreddit coolgithubprojects --limit 5 --mock

# Start HTTP proxy on :5000
python3 proxy.py --serve
```

### HTTP Proxy Mode
```bash
# Fetch posts via HTTP (mock mode)
curl "http://localhost:5000/r/coolgithubprojects?limit=5&mock=true"
```

## Limitations
- **Reddit blocks automated access** (403 errors). Use `--mock` for testing.
- **No OAuth support** (relies on `.json` endpoints).

## License
MIT