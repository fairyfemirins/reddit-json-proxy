# reddit-json-proxy: Reproducible Tutorial

## Prerequisites
- Python 3.10+
- Git

## Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/femirins/reddit-json-proxy.git
   cd reddit-json-proxy
   ```

2. Install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

## Usage
### CLI Mode (Mock Data)
1. Fetch posts from a subreddit:
   ```bash
   python3 proxy.py --subreddit coolgithubprojects --limit 5 --mock
   ```
   **Output:**
   ```json
   [
     {
       "id": "mock1",
       "title": "Mock Post",
       "url": "https://example.com",
       "score": 100,
       "author": "mock_user",
       "created_utc": 1234567890,
       "num_comments": 10,
       "subreddit": "coolgithubprojects"
     }
   ]
   ```

### HTTP Proxy Mode
1. Start the HTTP proxy:
   ```bash
   python3 proxy.py --serve
   ```

2. Fetch posts via HTTP (mock mode):
   ```bash
   curl "http://localhost:5000/r/coolgithubprojects?limit=5&mock=true"
   ```
   **Output:**
   ```json
   [
     {
       "id": "mock1",
       "title": "Mock Post",
       "url": "https://example.com",
       "score": 100,
       "author": "mock_user",
       "created_utc": 1234567890,
       "num_comments": 10,
       "subreddit": "coolgithubprojects"
     }
   ]
   ```

## License
MIT