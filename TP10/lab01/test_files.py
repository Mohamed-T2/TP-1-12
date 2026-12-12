
# test_files.py
# Проверка функций лабораторной работы 10

from pathlib import Path
from tempfile import TemporaryDirectory

from files_lab import read_matrix, selected_sum
from table import row_sums, column_sums

with TemporaryDirectory() as directory:

    path = Path(directory) / "matrix.txt"

    # Проверка обычной матрицы
    path.write_text("1 2\n7 -1\n", encoding="utf-8")

    assert read_matrix(path) == [[7, -1]]

    # Проверка матрицы 1x1
    path.write_text("1 1\n0\n", encoding="utf-8")

    assert read_matrix(path) == [[0]]

    # Проверка пустого файла
    path.write_text("", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Пустой файл не обнаружен"

    # Проверка неправильного заголовка
    path.write_text("0 3\n", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Неправильный заголовок не обнаружен"

    # Проверка неправильного количества элементов
    path.write_text("1 2\n1\n", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError as error:
        assert "Строка 2" in str(error)
    else:
        assert False, "Ошибка количества элементов не обнаружена"

    # Проверка нечислового элемента
    path.write_text("1 2\n1 x\n", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError as error:
        assert "Строка 2" in str(error)
    else:
        assert False, "Нечисловой элемент не обнаружен"

    # Проверка лишних строк
    path.write_text("1 1\n5\n6\n", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Лишняя строка не обнаружена"

    # Проверка отсутствующих файлов
    missing_path = Path(directory) / "missing.txt"

    try:
        read_matrix(missing_path)
    except FileNotFoundError:
        pass
    else:
        assert False, "Отсутствующий файл не обнаружен"

# Проверка сумм строк и столбцов
matrix = [
    [1, -2, 3],
    [4, 0, -6]
]

assert row_sums(matrix) == [2, -2]
assert column_sums(matrix) == [5, -2, -3]

# Проверка варианта 1
assert selected_sum(matrix) == 8

# Проверка отсутствия положительных элементов
assert selected_sum([[-2, -3], [0, -1]]) == 0

print("Все тесты успешно пройдены!")