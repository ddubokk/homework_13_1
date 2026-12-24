import re
from collections import Counter
from typing import Any


def process_bank_search(data: list[dict[str, Any]], search: str) -> list[dict[str, Any]]:
    """Принимает список словарей с банковскими операциями и строку поиска.
    Возвращает список операций, в описании которых найдена данная строка.
    """

    pattern = re.compile(re.escape(search), re.IGNORECASE)
    results = []

    for operation in data:
        description = operation.get("description")
        if isinstance(description, str):
            if pattern.search(description):
                results.append(operation)

    return results


def process_bank_operations(data: list[dict[str, Any]], categories: list[str]) -> dict[str, int]:
    """Подсчитывает количество банковских операций по заданным категориям."""

    matched_categories = []

    for operation in data:
        operation_description = operation.get("description")
        if isinstance(operation_description, str):
            if operation_description in categories:
                matched_categories.append(operation_description)

    counts = Counter(matched_categories)
    return dict(counts)
