from unittest.mock import patch

import pytest

from main import format_transaction, main


def test_format_transaction_json() -> None:
    """Тестирует форматирование транзакции из JSON-файла."""
    transaction = {
        "date": "2019-12-08T22:46:21.935582",
        "description": "Открытие вклада",
        "to": "Счет 90424923579946435907",
        "operationAmount": {"amount": "40542", "currency": {"name": "руб.", "code": "RUB"}},
    }
    expected = "08.12.2019 Открытие вклада\nСчет **5907\nСумма: 40542 руб."
    assert format_transaction(transaction) == expected


def test_format_transaction_csv() -> None:
    """Тестирует форматирование транзакции из CSV-файла."""
    transaction = {
        "date": "2019-11-12T10:00:00Z",
        "description": "Перевод с карты на карту",
        "from": "MasterCard 7771270000003727",
        "to": "Visa Platinum 1293380000009203",
        "amount": 130,
        "currency_name": "USD",
    }
    expected = (
        "12.11.2019 Перевод с карты на карту\n"
        "Mastercard 7771 27** **** 3727 -> Visa Platinum 1293 38** **** 9203\n"
        "Сумма: 130 USD"
    )
    assert format_transaction(transaction) == expected


def test_main_json_success(capsys: pytest.CaptureFixture[str]) -> None:
    """Тестирует основной сценарий работы программы с JSON-файлом."""
    sample_data = [
        {
            "state": "EXECUTED",
            "date": "2019-12-08T10:00:00",
            "description": "Открытие вклада",
            "to": "Счет 90424923579946435907",
            "operationAmount": {"amount": "40542", "currency": {"name": "руб.", "code": "RUB"}},
        }
    ]
    user_inputs = ["1", "test", "executed", "да", "по возрастанию", "да", "да", "вклада"]

    with (
        patch("main.get_transactions_from_json", return_value=sample_data),
        patch("builtins.input", side_effect=user_inputs),
    ):
        main()

    captured = capsys.readouterr()
    assert 'Статус операции "test" недоступен.' in captured.out
    assert "Всего банковских операций в выборке: 1" in captured.out
    assert "08.12.2019 Открытие вклада" in captured.out


def test_main_csv_empty(capsys: pytest.CaptureFixture[str]) -> None:
    """Тестирует вывод сообщения, если транзакции не найдены."""
    user_inputs = ["2", "CANCELED", "нет", "нет", "нет"]

    with (
        patch("main.read_transactions_csv", return_value=[]),
        patch("builtins.input", side_effect=user_inputs),
    ):
        main()

    captured = capsys.readouterr()
    assert "Не найдено ни одной транзакции, подходящей под ваши условия фильтрации" in captured.out
