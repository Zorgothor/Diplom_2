import os

from data.urls import DEFAULT_BASE_URL

BASE_URL = os.getenv("STELLAR_BURGERS_API_URL", DEFAULT_BASE_URL).rstrip("/")
