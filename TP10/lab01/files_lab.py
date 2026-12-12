
# files_lab.py
# Лабораторная работа 10
# Текстовые файлы и обработка ошибок

from pathlib import Path

def read_matrix(path):
    """Читает матрицу из текстового файла UTF-8."""

    path = Path(path)

    with open(path, "r", encoding="utf-8") as file:
        content = file.read()

    if not content:
        raise ValueError("Файл пустой")

    lines = content.splitlines()

    if not lines:
        raise ValueError("Файл пустой")

    # Проверка заголовка
    header = lines[0].split()

    if len(header) != 2:
        raise ValueError("Строка 1: ожидалось два числа")

    try:
        rows, columns = map(int, header)
    except ValueError:
        raise ValueError("Строка 1: размеры должны быть целыми числами")

    if rows <= 0 or columns <= 0:
        raise ValueError("Размеры матрицы должны быть положительными")

    # Проверка количества строк
    if len(lines) != rows + 1:
        raise ValueError(
            f"Ожидалось {rows} строк данных, получено {len(lines) - 1}"
        )

    matrix = []

    for index in range(rows):
        line_number = index + 2
        parts = lines[index + 1].split()

        if len(parts) != columns:
            raise ValueError(
                f"Строка {line_number}: ожидалось {columns} чисел"
            )

        try:
            row = [int(value) for value in parts]
        except ValueError:
            raise ValueError(
                f"Строка {line_number}: обнаружено нецелое число"
            )

        matrix.append(row)

    return matrix

def selected_sum(matrix):
    """Вариант 1: сумма положительных элементов."""
    total = 0

    for row in matrix:
        for element in row:
            if element > 0:
                total += element

    return total