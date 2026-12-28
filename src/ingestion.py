import logging
from pathlib import Path

import pandas as pd


# Create a logger for this module
logger = logging.getLogger(__name__)


# Custom exception for ingestion-related errors
class DataIngestionError(Exception):
    pass


class DataIngestion:
    """
    Loads and validates datasets from supported file formats.
    """

    SUPPORTED_FORMATS = {".csv", ".xlsx"}

    def __init__(self, file_path: str):

        self.file_path = Path(file_path)

        self.dataframe = None

    def validate_file(self):
        """
        Check whether the file exists and has
        a supported file format.
        """

        if not self.file_path.exists():
            raise DataIngestionError(
                f"File not found: {self.file_path}"
            )

        if not self.file_path.is_file():
            raise DataIngestionError(
                "The provided path is not a file."
            )

        extension = self.file_path.suffix.lower()

        if extension not in self.SUPPORTED_FORMATS:
            raise DataIngestionError(
                f"Unsupported file format: {extension}"
            )

        logger.info(
            "File validation successful: %s",
            self.file_path.name
        )

        return extension

    def load_data(self) -> pd.DataFrame:
        """
        Load a CSV or Excel file into a DataFrame.
        """

        self.dataframe = None

        extension = self.validate_file()

        try:

            if extension == ".csv":
                dataframe = pd.read_csv(self.file_path)

            elif extension == ".xlsx":
                dataframe = pd.read_excel(
                    self.file_path,
                    engine="openpyxl"
                )

        except pd.errors.EmptyDataError as error:

            raise DataIngestionError(
                "The dataset is empty."
            ) from error

        except Exception as error:

            raise DataIngestionError(
                f"Failed to load dataset: {error}"
            ) from error

        if dataframe.empty:

            raise DataIngestionError(
                "The dataset is empty."
            )

        self.dataframe = dataframe

        logger.info(
            "Dataset loaded successfully: %s",
            self.file_path.name
        )

        return self.dataframe

    def get_metadata(self) -> dict:
        """
        Extract structural information about
        the loaded dataset.
        """

        if self.dataframe is None:

            raise DataIngestionError(
                "Load the dataset before extracting metadata."
            )

        df = self.dataframe

        memory_bytes = df.memory_usage(
            index=True,
            deep=True
        ).sum()

        metadata = {

            "file_name": self.file_path.name,

            "file_format": self.file_path.suffix.lower(),

            "rows": int(df.shape[0]),

            "columns": int(df.shape[1]),

            "column_names": df.columns.tolist(),

            "data_types": {
                str(column): str(dtype)
                for column, dtype in df.dtypes.items()
            },

            "file_size_kb": round(
                self.file_path.stat().st_size / 1024,
                2
            ),

            "memory_usage_kb": round(
                float(memory_bytes) / 1024,
                2
            )
        }

        return metadata
