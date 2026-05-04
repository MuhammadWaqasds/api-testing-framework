"""
api_client.py — Reusable HTTP request wrapper for the GoREST API.

Centralises base URL, headers, and logging so test files stay clean.
"""

import os
import requests
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BASE_URL = "https://gorest.co.in/public/v2"


class APIClient:
    """Thin wrapper around requests to reduce boilerplate in tests."""

    def __init__(self, token: str = None):
        self.base_url = BASE_URL
        self.token = token or os.getenv("GOREST_TOKEN", "")
        self.session = requests.Session()
        if self.token:
            self.session.headers.update({
                "Authorization": f"Bearer {self.token}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            })

    # ── HTTP verbs ────────────────────────────────────────────────────────────

    def get(self, endpoint: str, params: dict = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        logger.info(f"GET {url} params={params}")
        return self.session.get(url, params=params)

    def post(self, endpoint: str, payload: dict) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        logger.info(f"POST {url} body={payload}")
        return self.session.post(url, json=payload)

    def put(self, endpoint: str, payload: dict) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        logger.info(f"PUT {url} body={payload}")
        return self.session.put(url, json=payload)

    def patch(self, endpoint: str, payload: dict) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        logger.info(f"PATCH {url} body={payload}")
        return self.session.patch(url, json=payload)

    def delete(self, endpoint: str) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        logger.info(f"DELETE {url}")
        return self.session.delete(url)

    # ── Helpers ───────────────────────────────────────────────────────────────

    def without_auth(self) -> "APIClient":
        """Return a copy of the client without Authorization header."""
        client = APIClient(token=None)
        client.session.headers.pop("Authorization", None)
        return client
