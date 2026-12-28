import pandas as pd
import pytest

from src.ingestion import (
    DataIngestion,
    DataIngestionError
)


def test_csv_loading(tmp_path):
    """Test loading a valid CSV file."""

    file_path = tmp_path / "sample.csv"

    pd.DataFrame({
        "id": [1, 2, 3],
        "amount": [100, 200, 300]
    }).to_csv(file_path, index=False)

    ingestion = DataIngestion(str(file_path))

    df = ingestion.load_data()

    assert df.shape == (3, 2)


def test_excel_loading(tmp_path):
    """Test loading a valid Excel file."""

    file_path = tmp_path / "sample.xlsx"

    pd.DataFrame({
        "id": [1, 2],
        "amount": [100, 200]
    }).to_excel(file_path, index=False)

    ingestion = DataIngestion(str(file_path))

    df = ingestion.load_data()

    assert df.shape == (2, 2)


def test_missing_file(tmp_path):
    """Test handling of nonexistent files."""

    file_path = tmp_path / "missing.csv"

    ingestion = DataIngestion(str(file_path))

    with pytest.raises(
        DataIngestionError,
        match="File not found"
    ):
        ingestion.load_data()


def test_unsupported_format(tmp_path):
    """Test rejection of unsupported formats."""

    file_path = tmp_path / "sample.txt"

    file_path.write_text("Sample text")

    ingestion = DataIngestion(str(file_path))

    with pytest.raises(
        DataIngestionError,
        match="Unsupported file format"
    ):
        ingestion.load_data()


def test_empty_dataset(tmp_path):
    """Test a CSV containing headers but no records."""

    file_path = tmp_path / "empty.csv"

    file_path.write_text("id,amount\n")

    ingestion = DataIngestion(str(file_path))

    with pytest.raises(
        DataIngestionError,
        match="dataset is empty"
    ):
        ingestion.load_data()


def test_blank_file(tmp_path):
    """Test a completely empty CSV file."""

    file_path = tmp_path / "blank.csv"

    file_path.touch()

    ingestion = DataIngestion(str(file_path))

    with pytest.raises(
        DataIngestionError,
        match="dataset is empty"
    ):
        ingestion.load_data()


def test_metadata(tmp_path):
    """Test dataset metadata extraction."""

    file_path = tmp_path / "sample.csv"

    pd.DataFrame({
        "id": [1, 2, 3],
        "amount": [100, 200, 300]
    }).to_csv(file_path, index=False)

    ingestion = DataIngestion(str(file_path))

    ingestion.load_data()

    metadata = ingestion.get_metadata()

    assert metadata["rows"] == 3
    assert metadata["columns"] == 2
    assert metadata["file_format"] == ".csv"
    assert metadata["column_names"] == ["id", "amount"]
    assert metadata["file_size_kb"] > 0
    assert metadata["memory_usage_kb"] > 0


def test_metadata_before_loading():
    """Test metadata access before loading a dataset."""

    ingestion = DataIngestion("sample.csv")

    with pytest.raises(
        DataIngestionError,
        match="Load the dataset"
    ):
        ingestion.get_metadata()


def test_directory_path(tmp_path):
    """Test rejection of directory paths."""

    ingestion = DataIngestion(str(tmp_path))

    with pytest.raises(
        DataIngestionError,
        match="not a file"
    ):
        ingestion.load_data()
