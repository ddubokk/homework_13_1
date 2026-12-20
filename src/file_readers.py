from typing import Any

import pandas as pd


def read_transactions_csv(file_path: str) -> list[dict[str, Any]]:
    """Считывает финансовые операции из CSV-файла и возвращает список словарей."""
    df = pd.read_csv(file_path, delimiter=";")
    return df.to_dict(orient="records")


def read_transactions_excel(file_path: str) -> list[dict[str, Any]]:
    """Считывает финансовые операции из Excel-файла и возвращает список словарей."""
    df = pd.read_excel(file_path)
    return df.to_dict(orient="records")
