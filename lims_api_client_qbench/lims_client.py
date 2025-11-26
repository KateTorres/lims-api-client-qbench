"""
Fake LIMS API client.

This simulates QBench using JSONPlaceholder.
"""

from typing import Any, Dict, List
import requests
from . import config
from .utils import get_logger

logger = get_logger(__name__)


class FakeLimsClient:
    def __init__(self):
        self.base_url = config.LIMS_BASE_URL
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

        if config.API_KEY:
            self.session.headers.update({"x-api-key": config.API_KEY})

    def list_samples(self) -> List[Dict[str, Any]]:
        logger.info("Fetching sample list from LIMS...")
        resp = self.session.get(
            f"{self.base_url}/posts", timeout=config.REQUEST_TIMEOUT
        )
        resp.raise_for_status()
        return resp.json()

    def get_sample(self, sample_id: int) -> Dict[str, Any]:
        logger.info(f"Fetching sample {sample_id} from LIMS...")
        resp = self.session.get(
            f"{self.base_url}/posts/{sample_id}",
            timeout=config.REQUEST_TIMEOUT,
        )
        resp.raise_for_status()
        return resp.json()

    def create_sample(self, title: str, body: str, client_id: int):
        logger.info("Creating new sample in LIMS...")
        payload = {"title": title, "body": body, "userId": client_id}

        resp = self.session.post(
            f"{self.base_url}/posts", json=payload, timeout=config.REQUEST_TIMEOUT
        )
        resp.raise_for_status()
        return resp.json()
