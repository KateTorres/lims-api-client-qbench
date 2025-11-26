"""
Integration workflow: LIMS → ERP
"""

from typing import Any, Dict
from .lims_client import FakeLimsClient
from .erp_client import FakeErpClient
from .utils import get_logger

logger = get_logger(__name__)


def map_sample_to_erp_payload(sample: Dict[str, Any]) -> Dict[str, Any]:
    """
    Map a LIMS sample into ERP/QMS structure.
    """

    return {
        "sample_external_id": f"SAMPLE-{sample['id']}",
        "status": "COMPLETED",
        "result_summary": sample.get("body", ""),
        "lims_title": sample.get("title", ""),
        "client_id": sample.get("userId"),
        "lims_system": "FakeLIMS-JSONPlaceholder",
    }


def sync_single_sample(sample_id: int) -> Dict[str, Any]:
    """
    Full integration pipeline for a single sample:
        1. Get sample from LIMS
        2. Map sample to ERP-compatible data
        3. Create ERP record
    """

    logger.info(f"Starting sync for sample {sample_id}")

    lims = FakeLimsClient()
    erp = FakeErpClient()

    # 1. Get sample
    sample = lims.get_sample(sample_id)

    # 2. Map to ERP structure
    logger.info("Mapping LIMS sample to ERP payload...")
    erp_payload = map_sample_to_erp_payload(sample)

    # 3. Create ERP record
    erp_record = erp.create_erp_record(erp_payload)

    logger.info("Sync completed successfully.")

    return {"sample": sample, "erp_record": erp_record}
