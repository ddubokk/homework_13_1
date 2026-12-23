from typing import Any, cast

import pandas as pd


def read_transactions_csv(file_path: str) -> list[dict[str, Any]]:
    """Считывает финансовые операции из CSV-файла и возвращает список словарей."""
    df = pd.read_csv(file_path, delimiter=",")
    return cast(list[dict[str, Any]], df.to_dict(orient="records"))


def read_transactions_excel(file_path: str) -> list[dict[str, Any]]:
    """Считывает финансовые операции из Excel-файла и возвращает список словарей."""
    df = pd.read_excel(file_path)
    return cast(list[dict[str, Any]], df.to_dict(orient="records"))
