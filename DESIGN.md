# reddit-json-proxy: Design Document

## 1. Problem Statement
Reddit blocks automated access (e.g., `praw`, `curl`) but exposes `.json` endpoints for all URLs. However, there is **no lightweight proxy** to:
1. Bypass Cloudflare (avoid 403 errors).
2. Cache responses (reduce rate-limiting).
3. Normalize data (flatten nested JSON).

## 2. Architecture
```
[Reddit .json] → [Proxy] → [Cache] → [Flatten] → [Output]
```

### 2.1 Components
- **Proxy**: Fetches `.json` endpoints (with mock mode for testing).
- **Cache**: SQLite for response caching.
- **Flatten**: Converts nested JSON into a tabular format.
- **HTTP Server**: Flask for programmatic access.

### 2.2 Data Flow
1. User requests a subreddit (CLI or HTTP).
2. Proxy fetches the `.json` endpoint (or uses mock data).
3. Response is cached (SQLite).
4. Data is flattened and returned.

## 3. Implementation Details
- **Proxy**: Uses `requests` with a custom `User-Agent`.
- **Cache**: SQLite for persistent storage.
- **Flatten**: `pandas`-compatible output.
- **Mock Mode**: Avoids 403 errors during testing.

## 4. Future Work
- Add support for pushshift.io (historical data).
- Improve error handling for rate-limiting.
- Add a web UI for non-technical users.

## 5. License
MIT