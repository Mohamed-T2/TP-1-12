
# analysis.py
# Лабораторная работа 11
# JSON и анализ данных


def validate_todos(data):
    """Проверяет структуру списка задач."""

    if not isinstance(data, list):
        raise ValueError("Корень JSON должен быть списком")

    used_ids = set()

    for index, task in enumerate(data):
        if not isinstance(task, dict):
            raise ValueError(f"Запись {index + 1} должна быть словарем")

        if "id" not in task:
            raise ValueError(f"Запись {index + 1}: отсутствует id")

        if "userId" not in task:
            raise ValueError(f"Запись {index + 1}: отсутствует userId")

        if "title" not in task:
            raise ValueError(f"Запись {index + 1}: отсутствует title")

        if "completed" not in task:
            raise ValueError(f"Запись {index + 1}: отсутствует completed")

        task_id = task["id"]
        user_id = task["userId"]
        title = task["title"]
        completed = task["completed"]

        if type(task_id) is not int or task_id <= 0:
            raise ValueError(f"Запись {index + 1}: id должен быть положительным целым числом")

        if type(user_id) is not int or user_id <= 0:
            raise ValueError(f"Запись {index + 1}: userId должен быть положительным целым числом")

        if task_id in used_ids:
            raise ValueError(f"Повторяющийся id: {task_id}")

        used_ids.add(task_id)

        if not isinstance(title, str) or not title.strip():
            raise ValueError(f"Запись {index + 1}: title не должен быть пустым")

        if type(completed) is not bool:
            raise ValueError(f"Запись {index + 1}: completed должен быть bool")

    return True


def completion_counts(todos):
    """Считает количество завершенных задач каждого пользователя."""

    counts = {}

    for task in todos:
        user_id = task["userId"]

        if user_id not in counts:
            counts[user_id] = 0

        if task["completed"]:
            counts[user_id] += 1

    return counts


def top_users(counts):
    """Возвращает пользователей с максимальным количеством задач."""

    if not counts:
        return []

    maximum = max(counts.values())

    if maximum == 0:
        return []

    return sorted([
        user_id
        for user_id, count in counts.items()
        if count == maximum
    ])


def select_tasks(todos, user_id, parameter=None):
    """Вариант 1: выбирает все задачи указанного пользователя."""

    return [
        task.copy()
        for task in todos
        if task["userId"] == user_id
    ]
