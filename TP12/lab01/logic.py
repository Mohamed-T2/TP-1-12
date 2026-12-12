
def validate_records(records):
    """
    Проверяет структуру и данные всех записей.
    Возвращает True, если данные корректны.
    """
    if not isinstance(records, list):
        raise ValueError("Корень JSON должен быть списком")

    required_keys = {"id", "title", "category", "amount", "completed"}
    used_ids = set()

    for record in records:
        if not isinstance(record, dict):
            raise ValueError("Каждая запись должна быть словарём")

        if not required_keys.issubset(record.keys()):
            raise ValueError("В записи отсутствуют обязательные поля")

        record_id = record["id"]
        title = record["title"]
        category = record["category"]
        amount = record["amount"]
        completed = record["completed"]

        if type(record_id) is not int or record_id <= 0:
            raise ValueError("ID должен быть положительным целым числом")

        if record_id in used_ids:
            raise ValueError("ID не должны повторяться")

        used_ids.add(record_id)

        if not isinstance(title, str) or not title.strip():
            raise ValueError("Название не должно быть пустым")

        if not isinstance(category, str) or not category.strip():
            raise ValueError("Категория не должна быть пустой")

        if type(amount) is not int or amount < 0:
            raise ValueError("Количество должно быть целым числом не меньше нуля")

        if type(completed) is not bool:
            raise ValueError("Статус должен быть True или False")

    return True


def add_record(records, title, category, amount):
    """Добавляет новую запись и изменяет исходный список."""
    title = title.strip()
    category = category.strip()

    if not title or not category:
        raise ValueError("Название и категория обязательны")

    if type(amount) is not int or amount < 0:
        raise ValueError("Количество должно быть целым числом не меньше нуля")

    new_id = max((record["id"] for record in records), default=0) + 1

    new_record = {
        "id": new_id,
        "title": title,
        "category": category,
        "amount": amount,
        "completed": False
    }

    records.append(new_record)
    return new_record


def find_records(records, query):
    """Ищет записи по подстроке названия без учёта регистра."""
    query = query.strip().casefold()

    if not query:
        raise ValueError("Поисковый запрос не должен быть пустым")

    return [
        record for record in records
        if query in record["title"].casefold()
    ]


def set_completed(records, record_id, completed):
    """Изменяет статус записи. Возвращает False, если ID не найден."""
    if type(completed) is not bool:
        raise ValueError("Статус должен быть True или False")

    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True

    return False


def delete_record(records, record_id):
    """Удаляет запись. Возвращает False, если ID не найден."""
    for index, record in enumerate(records):
        if record["id"] == record_id:
            del records[index]
            return True

    return False


def statistics(records):
    """Возвращает статистику, не изменяя исходный список."""
    total = len(records)
    completed = sum(1 for record in records if record["completed"])
    not_completed = total - completed
    total_amount = sum(record["amount"] for record in records)

    categories = {}

    for record in records:
        category = record["category"].strip()
        categories[category] = (
            categories.get(category, 0) + record["amount"]
        )

    return {
        "total": total,
        "completed": completed,
        "not_completed": not_completed,
        "total_amount": total_amount,
        "categories": dict(sorted(categories.items()))
    }
