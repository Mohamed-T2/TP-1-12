
# table.py
# Функции для работы с таблицами

def row_sums(matrix):
    """Суммы строк."""
    return [sum(row) for row in matrix]

def column_sums(matrix):
    """Суммы столбцов."""
    if not matrix:
        return []

    columns = len(matrix[0])
    sums = [0] * columns

    for row in matrix:
        for column in range(columns):
            sums[column] += row[column]

    return sums

def diagonal_pattern(size):
    """Создает диагональный узор."""
    if size < 1:
        raise ValueError("Размер должен быть положительным")

    matrix = []

    for row in range(size):
        current_row = []

        for column in range(size):
            if row == column:
                current_row.append(0)
            elif row < column:
                current_row.append(1)
            else:
                current_row.append(2)

        matrix.append(current_row)

    return matrix

def transform(matrix):
    """Вариант 1: отрицательные числа заменить нулями."""
    return [
        [0 if element < 0 else element for element in row]
        for row in matrix
    ]