"""
Simple wrapper around the `requests` library.

Keeping all HTTP calls behind one client class means:
- The base URL lives in exactly one place.
- Every test uses the same session (faster, reuses TCP connections).
- If the API changes (auth headers, base URL, etc.), we edit one file.
"""

import requests


class APIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

    def get(self, endpoint: str, params: dict = None):
        return self.session.get(f"{self.base_url}{endpoint}", params=params, timeout=10)

    def post(self, endpoint: str, json: dict = None):
        return self.session.post(f"{self.base_url}{endpoint}", json=json, timeout=10)

    def put(self, endpoint: str, json: dict = None):
        return self.session.put(f"{self.base_url}{endpoint}", json=json, timeout=10)

    def delete(self, endpoint: str):
        return self.session.delete(f"{self.base_url}{endpoint}", timeout=10)
