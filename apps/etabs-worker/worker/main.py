from worker.adapters.mock_etabs import MockEtabsAdapter


def main() -> None:
    adapter = MockEtabsAdapter()
    result = adapter.create_model({"operations": []})
    print(result)


if __name__ == "__main__":
    main()
