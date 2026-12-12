
# main.py
# Главная программа лабораторной работы 11

import json
from pathlib import Path

from analysis import (
    validate_todos,
    completion_counts,
    top_users,
    select_tasks
)


def read_positive_integer():
    """Запрашивает положительное целое число."""

    while True:
        try:
            number = int(input("Введите положительный user_id: "))

        except ValueError:
            print("Ошибка: нужно ввести целое число.")
            continue

        if number <= 0:
            print("Ошибка: число должно быть больше нуля.")
            continue

        return number


def save_json(path, data):
    """Сохраняет данные в JSON UTF-8."""

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def main():
    folder = Path(__file__).resolve().parent

    input_file = folder / "todos.json"
    leaders_file = folder / "leaders.json"
    selected_file = folder / "selected.json"

    try:
        # Чтение исходного JSON
        with open(input_file, "r", encoding="utf-8") as file:
            todos = json.load(file)

        # Проверка структуры
        validate_todos(todos)

        # Подсчет завершенных задач
        counts = completion_counts(todos)

        # Поиск лидеров
        leaders = top_users(counts)

        print("\nКоличество завершенных задач:")
        for user_id, count in sorted(counts.items()):
            print(f"Пользователь {user_id}: {count}")

        print("\nПользователи-лидеры:", leaders)

        # Сохранение завершенных задач лидеров
        leader_tasks = [
            task
            for task in todos
            if task["userId"] in leaders and task["completed"]
        ]

        # Запрашиваем пользователя для индивидуального варианта
        user_id = read_positive_integer()

        # Вариант 1: все задачи выбранного пользователя
        selected = select_tasks(todos, user_id)

        # Сохранение результатов
        save_json(leaders_file, leader_tasks)
        save_json(selected_file, selected)

        print("\nЗадачи лидеров сохранены в leaders.json")
        print("Выбранные задачи сохранены в selected.json")
        print("Количество выбранных задач:", len(selected))

    except FileNotFoundError:
        print("Ошибка: файл todos.json не найден.")

    except UnicodeError:
        print("Ошибка: неправильная кодировка файла.")

    except json.JSONDecodeError as error:
        print(f"Ошибка JSON: {error}")

    except ValueError as error:
        print(f"Ошибка структуры данных: {error}")

    except OSError as error:
        print(f"Ошибка доступа к файлу: {error}")


if __name__ == "__main__":
    main()
