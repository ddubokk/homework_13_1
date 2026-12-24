# Виджет банковских операций

Учебный Python-проект для обработки и безопасного отображения банковских данных. Программа умеет маскировать номера карт и счетов, форматировать даты, фильтровать и сортировать списки банковских операций, искать операции по описанию с помощью регулярных выражений, подсчитывать статистику по категориям, обрабатывать массивы транзакций с помощью генераторов, логировать выполнение функций через декораторы и стандартный модуль `logging`, загружать операции из JSON-, CSV- и Excel-файлов, конвертировать валюты через внешний API, а также взаимодействовать с пользователем через интерактивный консольный интерфейс.

## Содержание
- [Технологии](#технологии)
- [Установка и запуск](#установка-и-запуск)
- [Описание модулей](#описание-модулей)
- [Примеры использования](#примеры-использования)
- [Тестирование](#тестирование)
- [Что выполнено](#что-выполнено)
- [Автор](#автор)

## Технологии
- **Python 3.13+**
- **Poetry** — управление зависимостями и виртуальным окружением
- **Pandas** и **Openpyxl** — чтение и обработка финансовых транзакций из файлов форматов CSV и Excel (`.xlsx`)
- **Re** и **Collections (`Counter`)** — поиск операций по регулярным выражениям и подсчет статистики по категориям
- **Logging** — запись событий и ошибок работы модулей в `.log`-файлы
- **Requests** — выполнение HTTP-запросов к внешнему API конвертации валют
- **Python-dotenv** — загрузка переменных окружения из файла `.env`
- **Pytest** и **Pytest-cov** — модульное тестирование (`Mock`, `patch`, фикстуры, параметризация) и анализ покрытия кода
- **Flake8**, **Mypy**, **Black**, **Isort** — проверка стиля кода, форматирование и статическая типизация

## Установка и запуск

1. Скопируйте репозиторий к себе на компьютер:
```bash
git clone [https://github.com/ddubokk/homework_13_2](https://github.com/ddubokk/homework_13_2)
cd homework_13_1
```

2. Установите зависимости через Poetry:
```bash
poetry install
```

3. Настройте переменные окружения:
   - Создайте в корне проекта файл `.env` по образцу `.env.example`.
   - Укажите ваш API-ключ от сервиса [Exchange Rates Data API](https://apilayer.com):
   ```env
   API_KEY=your_api_key_here
   ```

4. Запустите интерактивную программу из корня проекта:
```bash
poetry run python main.py
```

## Описание модулей

1. **Точка входа и пользовательский интерфейс (`main.py`)** — функция `main`, связывающая все модули проекта. Предоставляет консольное меню для выбора источника данных (JSON, CSV, XLSX), фильтрации по статусу, сортировки по дате, отбора рублевых транзакций, поиска по ключевому слову и красивого вывода результатов.
2. **Маскировка карт и счетов (`src/masks.py`)** — функции `get_mask_card_number` и `get_mask_account` для скрытия номеров карт и банковских счетов с записью логов работы и ошибок в `logs/masks.log`.
3. **Форматирование данных (`src/widget.py`)** — функции `mask_account_card` и `get_date` для распознавания типа реквизитов и приведения дат к формату `ДД.ММ.ГГГГ`.
4. **Обработка операций (`src/processing.py`)** — функции `filter_by_state` и `sort_by_date` для фильтрации списков транзакций по статусу и сортировки по дате.
5. **Поиск и статистика по операциям (`src/search.py` / `src/processing.py`)** — функции `process_bank_search` (поиск транзакций по заданной строке в поле `description` с использованием библиотеки `re`) и `process_bank_operations` (подсчет количества операций по заданным категориям с помощью `collections.Counter`).
6. **Генераторы для работы с транзакциями (`src/generators.py`)** — функции-генераторы `filter_by_currency` (фильтрация операций по коду валюты), `transaction_descriptions` (поочередная выдача описаний операций) и `card_number_generator` (генерация номеров банковских карт в заданном диапазоне).
7. **Декораторы логирования (`src/decorators.py`)** — декоратор `log` для автоматической записи результатов выполнения функций или возникших ошибок с входными аргументами в файл или консоль.
8. **Работа с JSON-файлами (`src/utils.py`)** — функция `get_transactions_from_json` для чтения списка финансовых транзакций из JSON-файла с обработкой случаев отсутствующего, пустого или некорректного файла и записью логов в `logs/utils.log`.
9. **Конвертация валют через внешний API (`src/external_api.py`)** — функция `returns_transaction_amount`, которая возвращает сумму транзакции в рублях (`float`), обращаясь к внешнему API для конвертации операций в `USD` и `EUR`.
10. **Чтение транзакций из CSV и Excel (`src/file_readers.py`)** — функции `read_transactions_csv` и `read_transactions_excel` для загрузки финансовых операций из файлов `.csv` и `.xlsx` с использованием `pandas` в виде списка словарей.

## Примеры использования

### Поиск по описанию и подсчет категорий
```python
# Поиск транзакций по ключевому слову (с использованием re)
found_transactions = process_bank_search(transactions, "Перевод")

# Подсчет количества операций по категориям (с использованием Counter)
categories = ["Открытие вклада", "Перевод организации", "Перевод с карты на карту"]
category_stats = process_bank_operations(transactions, categories)
print(category_stats)
```

### Работа с CSV и Excel (`src/file_readers.py`)
```python
from src.file_readers import read_transactions_csv, read_transactions_excel

# 1. Загрузка списка транзакций из CSV-файла
csv_transactions = read_transactions_csv("data/transactions.csv")

# 2. Загрузка списка транзакций из Excel-файла
excel_transactions = read_transactions_excel("data/transactions_excel.xlsx")
```

### Работа с JSON и конвертация валют
```python
from src.external_api import returns_transaction_amount
from src.utils import get_transactions_from_json

# 1. Загрузка списка транзакций из JSON-файла
transactions = get_transactions_from_json("data/operations.json")

# 2. Получение суммы транзакции в рублях (с автоматической конвертацией USD/EUR)
if transactions:
    amount_in_rub = returns_transaction_amount(transactions[0])
    print(amount_in_rub)
```

### Работа с генераторами
```python
from src.generators import card_number_generator, filter_by_currency, transaction_descriptions

# 1. Фильтрация транзакций по валюте
usd_transactions = filter_by_currency(transactions, "USD")
for _ in range(2):
    print(next(usd_transactions))

# 2. Получение описаний операций по очереди
descriptions = transaction_descriptions(transactions)
for _ in range(5):
    print(next(descriptions))

# 3. Генерация номеров карт в формате XXXX XXXX XXXX XXXX
for card_number in card_number_generator(1, 5):
    print(card_number)
```

### Логирование с помощью декоратора `log`
```python
from src.decorators import log

# Запись логов в файл
@log(filename="mylog.txt")
def my_function(x: int, y: int) -> int:
    return x + y

# Вывод логов в консоль (если filename не указан)
@log()
def divide(x: int, y: int) -> float:
    return x / y
```

## Тестирование

Для проверки корректности работы всех функций проекта написаны модульные тесты с использованием **pytest**, фикстур (`@pytest.fixture`, `capsys`, `tmp_path`, `monkeypatch`), параметризации (`@pytest.mark.parametrize`), а также `Mock` и `patch` (`unittest.mock`) для изоляции файловых операций и сетевых запросов к API.

### Структура тестов
- `tests/conftest.py` — общие фикстуры с тестовыми наборами банковских операций.
- `tests/test_masks.py` — тесты для функций маскирования номеров карт и счетов (`src/masks.py`).
- `tests/test_widget.py` — тесты для функций обработки реквизитов и форматирования дат (`src/widget.py`).
- `tests/test_processing.py` — тесты для фильтрации, сортировки, поиска по регулярным выражениям и подсчета категорий.
- `tests/test_generators.py` — тесты для функций-генераторов (`src/generators.py`).
- `tests/test_decorators.py` — тесты для декоратора логирования (`src/decorators.py`).
- `tests/test_utils.py` — тесты для чтения транзакций из JSON-файла с использованием `mock_open` и `patch` (`src/utils.py`).
- `tests/test_external_api.py` — тесты для конвертации валют с использованием `patch` (`src/external_api.py`).
- `tests/test_file_readers.py` — тесты для чтения транзакций из CSV- и Excel-файлов с использованием `patch` (`src/file_readers.py`).
- `tests/test_main.py` — тесты для пользовательского сценария в `main.py`.

### Запуск тестов и проверка покрытия
Для запуска всех тестов выполните команду:
```bash
poetry run pytest
```

Для запуска тестов с подсчетом покрытия кода и генерацией HTML-отчета выполните:
```bash
poetry run pytest --cov=src --cov-report=html
```
Покрытие функционального кода тестами составляет **более 80%** (актуальный HTML-отчет сохранен в директории `htmlcov/index.html`).

## Что выполнено
- [x] Настроен проект и окружение через Poetry
- [x] Написаны функции маскирования карт и счетов (`src/masks.py`)
- [x] Добавлен модуль обработки данных карт, счетов и дат (`src/widget.py`)
- [x] Реализованы функции фильтрации по статусу и сортировки по дате (`src/processing.py`)
- [x] Реализован поиск операций по описанию с помощью регулярных выражений (`re`) и подсчет операций по категориям (`Counter`)
- [x] Реализован модуль генераторов для обработки транзакций и генерации номеров карт (`src/generators.py`)

## Автор

- [Alex Bakal (ddubokk)](https://github.com/ddubokk)
