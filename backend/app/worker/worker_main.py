from app.worker.worker_factory import get_vector_ingest_worker


def main() -> None:
    worker = get_vector_ingest_worker()
    worker.run()


if __name__ == "__main__":
    main()
