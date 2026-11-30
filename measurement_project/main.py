import json
import logging
from pathlib import Path
from utils.reader import reader_numbers, validator_numbers
from utils.statistics import calculator_average, find_max, find_min

Path("logs").mkdir(exist_ok=True)
with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)


LOG_FILE = Path(config["log_file"])


def init_session() -> int:
    session_number = 1

    if LOG_FILE.exists():
        with open("LOG_FILE", "r", encoding="utf-8") as f:
            content = f.read()
            session_number = content.count("=== СЕССИЯ") + 1

        with open("LOG_FILE", "a", encoding="utf-8") as f:
            prefix = "\n" if session_number > 1 else ""
            f.write(f"{prefix}=== СЕССИЯ {session_number} === \n")

        return session_number

session_id = init_session()

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    encoding="utf-8",
)


def main():
    logging.info(f"Старт сессии {session_id}. Рабочий каталог: {Path.cwd()}")

    file_path = Path(config["data_file"])

    try:
        numbers = reader_numbers(file_path)
        validator_numbers(numbers)
    except FileNotFoundError:
        logging.error("Нет такого файла")
        return
    except ValueError as error:
        logging.error(f"Ошибка данных: {error}")
        return

    logging.info(f"Прочитано чисел: {len(numbers)}")
    logging.info(f"Среднее: {calculator_average(numbers)}")
    logging.info(f"Наименьшее: {find_min(numbers)}")
    logging.info(f"Наибольшее: {find_max(numbers)}")
    logging.info("Программа завершила работу")


if __name__ == "__main__":
    main()