import json
import logging
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

logger = logging.getLogger("cashback")
logger.setLevel(logging.DEBUG)
file_handler = logging.FileHandler(f"{BASE_DIR}/logs/cashback.log", mode="w", encoding="utf-8")
file_formatter = logging.Formatter("%(asctime)s:%(filename)s:%(levelname)s: %(message)s")
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)


def user_data(data_file: str) -> list[dict]:
    """
    Загружает данные из Excel-файла по указанному названию.

    args:
        data_file (str): имя файла с данными, расположенного в папке 'data'.

    return:
        dict: список словарей с данными о транзакциях.
    """

    logger.info("Начало работы функции user_data")
    full_path = BASE_DIR / f"data/{data_file}"
    transactions_data = pd.read_excel(full_path)
    logger.info("Файл прочитан. Преобразование в список словарей. Конец работы функции user_data")
    return transactions_data.to_dict(orient='records')


def favorable_cashback(data: str, year: int, month: int) -> str:
    """
    Возвращает список категорий с суммами кешбэка в формате json за заданный месяц и год.

    args:
        data (str): название файла с данными. Преобразуется в список словарей.
        year (int): фильтр года.
        month (int): фильтр месяца.

    return:
        str: список категорий и сумм кешбэка в формате json.
    """

    logger.info("Начало работы функции favorable_cashback")
    data_list = user_data(data)
    data_frame = pd.DataFrame(data_list)
    logger.info("Список словарей преобразован в DataFrame")
    data_frame["Дата платежа"] = pd.to_datetime(data_frame["Дата платежа"], dayfirst=True)
    logger.info("Дата платежа отформатирована в формат даты")
    filtered_data = data_frame[
        (data_frame["Дата платежа"].dt.year == year) &
        (data_frame["Дата платежа"].dt.month == month)
    ]
    logger.info("Отфильтровано по году и месяцу")
    sorted_cashback = filtered_data.groupby('Категория')['Кэшбэк'].sum().to_dict()
    logger.info("Кэшбэк посчитан по категориям. Преобразование в json. Конец работы функции favorable_cashback")
    return json.dumps(sorted_cashback, ensure_ascii=False, indent=4)


result = user_data("operations.xlsx")
print(result)
print(favorable_cashback("operations.xlsx", 2020, 9))
