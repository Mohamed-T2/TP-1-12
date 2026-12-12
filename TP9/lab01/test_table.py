
# test_table.py
# Проверка функций лабораторной работы 9

from table import row_sums, column_sums, diagonal_pattern, transform


# Проверка матрицы 2x3
matrix = [[1, 2, 3], [4, 5, 6]]

assert row_sums(matrix) == [6, 15]
assert column_sums(matrix) == [5, 7, 9]


# Проверка матрицы 1x1
assert row_sums([[7]]) == [7]
assert column_sums([[7]]) == [7]
assert diagonal_pattern(1) == [[0]]


# Проверка матрицы с одним столбцом
assert row_sums([[1], [-1], [0]]) == [1, -1, 0]
assert column_sums([[1], [-1], [0]]) == [0]


# Проверка пустой матрицы
assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []


# Проверка диагонального узора
assert diagonal_pattern(3) == [
    [0, 1, 1],
    [2, 0, 1],
    [2, 2, 0]
]


# Проверка варианта 1
control = [[-2, 0, 3], [4, -5, 6]]

result = transform(control)

assert result == [
    [0, 0, 3],
    [4, 0, 6]
]


# Проверка независимости матриц
result[0][0] = 100

assert control == [
    [-2, 0, 3],
    [4, -5, 6]
]


print("Все тесты успешно пройдены!")
