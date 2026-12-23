from typing import Any
from unittest.mock import patch

from src.file_readers import read_transactions_csv, read_transactions_excel


@patch("src.file_readers.pd.read_csv")
def test_read_transactions_csv(mock_read_csv: Any) -> None:
    """Тестирует считывание финансовых операций из CSV-файла."""
    expected_data = [
        {"id": 650703, "state": "EXECUTED", "amount": 16210},
        {"id": 3598919, "state": "EXECUTED", "amount": 29740},
    ]
    mock_read_csv.return_value.to_dict.return_value = expected_data

    result = read_transactions_csv("data/transactions.csv")

    assert result == expected_data
    mock_read_csv.assert_called_once_with("data/transactions.csv", delimiter=",")
    mock_read_csv.return_value.to_dict.assert_called_once_with(orient="records")


@patch("src.file_readers.pd.read_excel")
def test_read_transactions_excel(mock_read_excel: Any) -> None:
    """Тестирует считывание финансовых операций из Excel-файла."""
    expected_data = [
        {"id": 650703, "state": "EXECUTED", "amount": 16210},
        {"id": 3598919, "state": "EXECUTED", "amount": 29740},
    ]
    mock_read_excel.return_value.to_dict.return_value = expected_data

    result = read_transactions_excel("data/transactions_excel.xlsx")

    assert result == expected_data
    mock_read_excel.assert_called_once_with("data/transactions_excel.xlsx")
    mock_read_excel.return_value.to_dict.assert_called_once_with(orient="records")
