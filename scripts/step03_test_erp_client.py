from lims_api_client_qbench.erp_client import FakeErpClient


def main():
    client = FakeErpClient()

    payload = {
        "sample_external_id": "SMP-0001",
        "status": "COMPLETED",
        "result_summary": "All good",
        "lims_system": "FakeLIMS",
    }

    print("Creating ERP record...")
    created = client.create_erp_record(payload)
    print(created)


if __name__ == "__main__":
    main()
