from lims_api_client_qbench.lims_client import FakeLimsClient


def main():
    client = FakeLimsClient()

    print("\nListing samples...")
    samples = client.list_samples()
    print(samples[:2])

    print("\nFetching sample 1...")
    sample = client.get_sample(1)
    print(sample)

    print("\nCreating new sample...")
    created = client.create_sample(
        title="Stability sample API-123",
        body="Pulled at 30 days, all results passing.",
        client_id=42,
    )
    print(created)


if __name__ == "__main__":
    main()
