
import json
from pathlib import Path

from logic import validate_records


def load_records(path):
    """
    Загружает записи из JSON-файла.
    Если файл отсутствует, возвращает пустой список.
    Проверяет структуру данных перед использованием.
    """
    file_path = Path(path)

    if not file_path.exists():
        return []

    try:
        with file_path.open("r", encoding="utf-8") as file:
            records = json.load(file)

        validate_records(records)
        return records

    except json.JSONDecodeError as error:
        raise ValueError(f"Ошибка формата JSON: {error}") from error

    except UnicodeError as error:
        raise ValueError(f"Ошибка кодировки файла: {error}") from error


def save_records(path, records):
    """
    Проверяет данные и сохраняет их в JSON UTF-8.
    Не сообщает об успехе до завершения записи.
    """
    validate_records(records)

    file_path = Path(path)

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(
            records,
            file,
            ensure_ascii=False,
            indent=4
        )
