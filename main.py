from typing import Any

from src.file_readers import read_transactions_csv, read_transactions_excel
from src.generators import filter_by_currency
from src.processing import filter_by_state, sort_by_date
from src.search import process_bank_search
from src.utils import get_transactions_from_json
from src.widget import get_date, mask_account_card


def format_transaction(transaction: dict[str, Any]) -> str:
    """Форматирует одну банковскую операцию для вывода в консоль."""
    date = get_date(str(transaction.get("date", "")))
    description = str(transaction.get("description", ""))

    from_info = transaction.get("from")
    to_info = transaction.get("to")

    if isinstance(from_info, str) and isinstance(to_info, str):
        accounts_line = f"{mask_account_card(from_info)} -> {mask_account_card(to_info)}"
    elif isinstance(to_info, str):
        accounts_line = mask_account_card(to_info)
    else:
        accounts_line = ""

    operation_amount = transaction.get("operationAmount")
    if isinstance(operation_amount, dict):
        amount = operation_amount.get("amount", "")
        currency = operation_amount.get("currency", {}).get("name", "")
    else:
        amount = transaction.get("amount", "")
        currency = transaction.get("currency_name", "")

    return f"{date} {description}\n{accounts_line}\nСумма: {amount} {currency}"


def main() -> None:
    """Основная функция для взаимодействия с пользователем и фильтрации транзакций."""
    print(
        "Привет! Добро пожаловать в программу работы с банковскими транзакциями.\n"
        "Выберите необходимый пункт меню:\n"
        "1. Получить информацию о транзакциях из JSON-файла\n"
        "2. Получить информацию о транзакциях из CSV-файла\n"
        "3. Получить информацию о транзакциях из XLSX-файла"
    )

    while True:
        choice = input("Пользователь: ").strip()
        if choice == "1":
            print("Для обработки выбран JSON-файла.")
            transactions = get_transactions_from_json("data/operations.json")
            break
        if choice == "2":
            print("Для обработки выбран CSV-файла.")
            transactions = read_transactions_csv("data/transactions.csv")
            break
        if choice == "3":
            print("Для обработки выбран XLSX-файла.")
            transactions = read_transactions_excel("data/transactions_excel.xlsx")
            break
        print("Некорректный выбор. Пожалуйста, введите 1, 2 или 3.")

    available_statuses = {"EXECUTED", "CANCELED", "PENDING"}
    while True:
        print(
            "Введите статус, по которому необходимо выполнить фильтрацию.\n"
            "Доступные для фильтровки статусы: EXECUTED, CANCELED, PENDING"
        )
        raw_status = input("Пользователь: ").strip()
        status = raw_status.upper()
        if status in available_statuses:
            print(f'Операции отфильтрованы по статусу "{status}"')
            transactions = filter_by_state(transactions, status)
            break
        print(f'Статус операции "{raw_status}" недоступен.\n')

    print("Отсортировать операции по дате? Да/Нет")
    if input("Пользователь: ").strip().lower() == "да":
        print("Отсортировать по возрастанию или по убыванию?")
        order = input("Пользователь: ").strip().lower()
        reverse = "возрастани" not in order
        transactions = [tx for tx in transactions if isinstance(tx.get("date"), str)]
        transactions = sort_by_date(transactions, reverse=reverse)

    print("Выводить только рублевые транзакции? Да/Нет")
    if input("Пользователь: ").strip().lower() == "да":
        transactions = list(filter_by_currency(transactions, "RUB"))

    print("Отфильтровать список транзакций по определенному слову в описании? Да/Нет")
    if input("Пользователь: ").strip().lower() == "да":
        search_word = input("Введите слово для поиска: ").strip()
        transactions = process_bank_search(transactions, search_word)

    print("Распечатываю итоговый список транзакций...")
    if not transactions:
        print("Не найдено ни одной транзакции, подходящей под ваши условия фильтрации")
        return

    print(f"\nВсего банковских операций в выборке: {len(transactions)}\n")
    for transaction in transactions:
        print(format_transaction(transaction))
        print()


if __name__ == "__main__":
    main()
