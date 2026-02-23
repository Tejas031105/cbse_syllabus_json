import re
import time
import logging
import requests
from typing import Optional
from config import HEADERS, REQUEST_TIMEOUT, RETRY_COUNT, RATE_LIMIT_SECONDS

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def clean_text(text: Optional[str]) -> str:
    if not text:
        return ""
    return re.sub(r"\s+", " ", text).strip()


def fetch_html(url: str) -> str:
    """Fetch HTML with retry mechanism."""
    for attempt in range(RETRY_COUNT):
        try:
            logging.info(f"Fetching: {url} (Attempt {attempt+1})")
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()

            time.sleep(RATE_LIMIT_SECONDS)
            return response.text

        except Exception as e:
            logging.warning(f"Attempt {attempt+1} failed: {e}")

    logging.error(f"Failed to fetch after {RETRY_COUNT} attempts: {url}")
    return ""