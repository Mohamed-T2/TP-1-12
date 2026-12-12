
from pathlib import Path

from logic import (
    validate_records,
    add_record,
    find_records,
    set_completed,
    delete_record,
    statistics
)

from storage import load_records, save_records


DATA_FILE = Path(__file__).with_name("data.json")


def show_records(records):
    """Выводит все записи по возрастанию ID."""
    if not records:
        print("\nНет записей.")
        return

    print("\n========== СПИСОК ЗАНЯТИЙ ==========")

    for record in sorted(records, key=lambda item: item["id"]):
        status = "Выполнено" if record["completed"] else "Не выполнено"

        print(f"\nID: {record['id']}")
        print(f"Название: {record['title']}")
        print(f"Категория: {record['category']}")
        print(f"Количество: {record['amount']} часов")
        print(f"Статус: {status}")


def input_positive_id():
    """Запрашивает положительный ID."""
    while True:
        try:
            record_id = int(input("Введите ID: "))

            if record_id <= 0:
                print("ID должен быть положительным.")
                continue

            return record_id

        except ValueError:
            print("Введите целое число.")


def add_new_record(records):
    """Запрашивает данные и добавляет новую запись."""
    while True:
        title = input("Название занятия: ").strip()

        if title:
            break

        print("Название не должно быть пустым.")

    while True:
        category = input("Категория: ").strip()

        if category:
            break

        print("Категория не должна быть пустой.")

    while True:
        try:
            amount = int(input("Количество часов: "))

            if amount < 0:
                print("Количество не может быть отрицательным.")
                continue

            break

        except ValueError:
            print("Введите целое число.")

    record = add_record(records, title, category, amount)
    print(f"Запись успешно добавлена. ID: {record['id']}")


def search_records(records):
    """Ищет занятия по названию."""
    query = input("Введите название или его часть: ")

    try:
        found = find_records(records, query)

        if not found:
            print("Записи не найдены.")
        else:
            show_records(found)

    except ValueError as error:
        print(f"Ошибка: {error}")


def change_status(records):
    """Устанавливает выбранный статус занятия."""
    record_id = input_positive_id()

    record = next(
        (item for item in records if item["id"] == record_id),
        None
    )

    if record is None:
        print("Запись с таким ID не найдена.")
        return

    while True:
        answer = input(
            "Введите 1 — выполнено, 0 — не выполнено: "
        ).strip()

        if answer == "1":
            completed = True
            break
        elif answer == "0":
            completed = False
            break
        else:
            print("Введите только 1 или 0.")

    set_completed(records, record_id, completed)
    print("Статус успешно изменён.")


def remove_record(records):
    """Удаляет запись после подтверждения."""
    record_id = input_positive_id()

    if not any(item["id"] == record_id for item in records):
        print("Запись с таким ID не найдена.")
        return

    answer = input("Вы действительно хотите удалить запись? (да/нет): ")
    
    if answer.strip().casefold() == "да":
        delete_record(records, record_id)
        print("Запись удалена.")
    else:
        print("Удаление отменено.")


def show_statistics(records):
    """Выводит общую статистику и статистику по категориям."""
    result = statistics(records)

    print("\n========== СТАТИСТИКА ==========")
    print(f"Всего занятий: {result['total']}")
    print(f"Выполнено: {result['completed']}")
    print(f"Не выполнено: {result['not_completed']}")
    print(f"Всего запланировано часов: {result['total_amount']}")

    print("\nЧасы по категориям:")

    if not result["categories"]:
        print("Нет данных.")
    else:
        for category, amount in result["categories"].items():
            print(f"{category}: {amount} часов")


def save_data(records):
    """Сохраняет данные и сообщает об успехе только после записи."""
    try:
        save_records(DATA_FILE, records)
        print("Данные успешно сохранены.")
        return True

    except (OSError, ValueError) as error:
        print(f"Ошибка сохранения: {error}")
        return False


def main():
    """Главная функция программы."""
    try:
        records = load_records(DATA_FILE)
        validate_records(records)

    except (OSError, ValueError) as error:
        print(f"Ошибка загрузки данных: {error}")
        print("Программа завершает работу. Исходный файл не изменён.")
        return

    if not DATA_FILE.exists():
        print("Файл data.json не найден. Начинаем с пустого списка.")

    while True:
        print("\n===================================")
        print("       ПЛАН УЧЕБНЫХ ЗАНЯТИЙ")
        print("===================================")
        print("1. Показать записи")
        print("2. Добавить запись")
        print("3. Найти записи")
        print("4. Изменить статус")
        print("5. Удалить запись")
        print("6. Показать статистику")
        print("7. Сохранить данные")
        print("8. Выйти")
        print("===================================")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            show_records(records)

        elif choice == "2":
            add_new_record(records)

        elif choice == "3":
            search_records(records)

        elif choice == "4":
            change_status(records)

        elif choice == "5":
            remove_record(records)

        elif choice == "6":
            show_statistics(records)

        elif choice == "7":
            save_data(records)

        elif choice == "8":
            while True:
                answer = input(
                    "Сохранить данные перед выходом? (да/нет): "
                ).strip().casefold()

                if answer == "да":
                    if save_data(records):
                        print("До свидания!")
                        return
                    break

                elif answer == "нет":
                    print("До свидания!")
                    return

                else:
                    print("Введите да или нет.")

        else:
            print("Неверная команда. Попробуйте ещё раз.")


if __name__ == "__main__":
    main()
