"""
Fake ERP / QMS API client.

Simulates SAP or TrackWise using JSONPlaceholder.
"""

from typing import Any, Dict
import requests
from . import config
from .utils import get_logger

logger = get_logger(__name__)


class FakeErpClient:
    def __init__(self):
        self.base_url = config.ERP_BASE_URL
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def create_erp_record(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        logger.info("Sending ERP/QMS record...")
        resp = self.session.post(
            f"{self.base_url}/comments",
            json=payload,
            timeout=config.REQUEST_TIMEOUT,
        )
        resp.raise_for_status()
        return resp.json()
