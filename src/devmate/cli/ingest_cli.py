import logging

from devmate.runtime.logging import setup_logging
from devmate.rag.ingest import run_ingestion


def main():
    setup_logging()
    logger = logging.getLogger("ingest-cli")

    logger.info("Running ingestion")

    run_ingestion("docs")


if __name__ == "__main__":
    main()