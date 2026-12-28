
import json
import logging
from pathlib import Path

from src.ingestion import (
    DataIngestion,
    DataIngestionError
)


# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent


def main():

    print("=" * 60)
    print("DATASENTINEL AI")
    print("Data Ingestion Engine")
    print("=" * 60)

    file_path = (
        BASE_DIR
        / "data"
        / "raw"
        / "current_data.csv"
    )

    try:

        # Create ingestion object
        ingestion = DataIngestion(str(file_path))

        # Load dataset
        df = ingestion.load_data()

        # Extract metadata
        metadata = ingestion.get_metadata()

        print("\nDATASET PREVIEW")
        print("-" * 60)

        print(df.head())

        print("\nDATASET METADATA")
        print("-" * 60)

        print(json.dumps(metadata, indent=4))

        print("\nData ingestion completed successfully.")

    except DataIngestionError as error:

        logger.error(
            "Data ingestion failed: %s",
            error
        )

        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
