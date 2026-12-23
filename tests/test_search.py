from typing import Any

import pytest

from src.search import process_bank_operations, process_bank_search


@pytest.fixture
def sample_operations() -> list[dict[str, Any]]:
    """Фикстура со списком тестовых банковских операций."""
    return [
        {"id": 1, "description": "Перевод организации"},
        {"id": 2, "description": "Открытие вклада"},
        {"id": 3, "description": "Перевод с карты на карту"},
        {"id": 4, "description": "Перевод организации"},
        {"id": 5, "description": None},
        {"id": 6},
    ]


@pytest.mark.parametrize(
    "search_str, expected_ids",
    [
        ("Перевод", [1, 3, 4]),
        ("перевод", [1, 3, 4]),
        ("организации", [1, 4]),
        ("вклада", [2]),
        ("несуществующий текст", []),
    ],
)
def test_process_bank_search(
    sample_operations: list[dict[str, Any]],
    search_str: str,
    expected_ids: list[int],
) -> None:
    """Тестирует поиск операций по подстроке в описании без учета регистра."""
    result = process_bank_search(sample_operations, search_str)
    assert [item["id"] for item in result] == expected_ids


def test_process_bank_search_empty_data() -> None:
    """Тестирует работу поиска на пустом списке операций."""
    assert process_bank_search([], "Перевод") == []


def test_process_bank_operations(sample_operations: list[dict[str, Any]]) -> None:
    """Тестирует подсчет количества операций по заданным категориям."""
    categories = ["Перевод организации", "Открытие вклада", "Покупка в магазине"]
    result = process_bank_operations(sample_operations, categories)
    assert result == {"Перевод организации": 2, "Открытие вклада": 1}


def test_process_bank_operations_empty() -> None:
    """Тестирует подсчет категорий при пустом списке операций или категорий."""
    assert process_bank_operations([], ["Открытие вклада"]) == {}
    assert process_bank_operations([{"description": "Открытие вклада"}], []) == {}
