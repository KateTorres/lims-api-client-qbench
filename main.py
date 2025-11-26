"""
Main CLI entry point for the integration pipeline.
"""

import argparse
from lims_api_client_qbench.integrator import sync_single_sample


def main():
    parser = argparse.ArgumentParser(
        description="Sync a single LIMS sample into ERP."
    )
    parser.add_argument(
        "--sample-id",
        type=int,
        required=True,
        help="LIMS sample ID to sync (1-100 for JSONPlaceholder)",
    )
    args = parser.parse_args()

    result = sync_single_sample(args.sample_id)

    print("\n=== LIMS SAMPLE ===")
    print(result["sample"])

    print("\n=== ERP RECORD ===")
    print(result["erp_record"])


if __name__ == "__main__":
    main()
