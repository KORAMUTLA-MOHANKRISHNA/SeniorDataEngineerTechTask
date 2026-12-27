import logging
from typing import Any
import requests

logger = logging.getLogger(__name__)
BASE_URL = "https://jsonplaceholder.typicode.com"

def fetch_json(endpoint: str, timeout: int = 15) -> list[dict[str, Any]]:
    url = f"{BASE_URL}{endpoint}"
    logger.info("Fetching %s", url)
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, list):
        raise ValueError(f"Expected list from {url}, got {type(data).__name__}")
    return data
