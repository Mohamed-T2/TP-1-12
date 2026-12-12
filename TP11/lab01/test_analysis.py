
# test_analysis.py
# Автоматические тесты лабораторной работы 11

import json
from pathlib import Path
from tempfile import TemporaryDirectory

from analysis import (
    validate_todos,
    completion_counts,
    top_users,
    select_tasks
)


# Учебный набор данных
todos = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True}
]


# Проверка структуры
assert validate_todos(todos) is True


# Проверка количества завершенных задач
counts = completion_counts(todos)

assert counts == {
    5: 2,
    10: 2
}


# Проверка лидеров
assert top_users(counts) == [5, 10]


# Проверка завершенных задач лидеров
leaders = [
    task for task in todos
    if task["userId"] in top_users(counts) and task["completed"]
]

assert [task["id"] for task in leaders] == [1, 3, 4, 5]


# Проверка варианта 1
selected = select_tasks(todos, 5)

assert [task["id"] for task in selected] == [1, 2, 5]


# Неизвестный пользователь
assert select_tasks(todos, 100) == []


# Пустой список
assert validate_todos([]) is True
assert completion_counts([]) == {}
assert top_users({}) == []


# Пользователи без завершенных задач
unfinished = [
    {"id": 1, "userId": 5, "title": "Тест", "completed": False},
    {"id": 2, "userId": 10, "title": "Файл", "completed": False}
]

assert completion_counts(unfinished) == {5: 0, 10: 0}
assert top_users(completion_counts(unfinished)) == []


# Проверка одного лидера
assert top_users({5: 3, 10: 1}) == [5]


# Проверка нескольких лидеров
assert top_users({5: 2, 10: 2, 15: 1}) == [5, 10]


# Проверка дублирующихся ID
invalid_duplicate = [
    {"id": 1, "userId": 5, "title": "Тест", "completed": True},
    {"id": 1, "userId": 10, "title": "Файл", "completed": False}
]

# Проверка отсутствующего userId
invalid_user = [
    {"id": 1, "title": "Тест", "completed": True}
]

# Проверка неправильного completed
invalid_completed = [
    {"id": 1, "userId": 5, "title": "Тест", "completed": "false"}
]

# Проверка bool вместо id
invalid_id = [
    {"id": True, "userId": 5, "title": "Тест", "completed": True}
]

# Проверка неправильного корня
invalid_root = {"id": 1}

# Проверка пустого названия
invalid_title = [
    {"id": 1, "userId": 5, "title": "  ", "completed": True}
]


invalid_cases = [
    invalid_duplicate,
    invalid_user,
    invalid_completed,
    invalid_id,
    invalid_root,
    invalid_title
]

for invalid_data in invalid_cases:
    try:
        validate_todos(invalid_data)
    except ValueError:
        pass
    else:
        assert False, "Ошибка структуры не обнаружена"


# Проверка сохранения и повторного чтения JSON
with TemporaryDirectory() as directory:
    path = Path(directory) / "result.json"

    with open(path, "w", encoding="utf-8") as file:
        json.dump(selected, file, ensure_ascii=False, indent=2)

    with open(path, "r", encoding="utf-8") as file:
        restored = json.load(file)

    assert restored == selected


# Проверка, что исходные записи не изменились
assert todos[0]["id"] == 1
assert todos[0]["title"] == "Ввод"


print("Все тесты успешно пройдены!")
