
# main.py
# Главная программа лабораторной работы 9

from table import row_sums, column_sums, diagonal_pattern, transform


def input_matrix():
    while True:
        try:
            rows = int(input("Количество строк: "))
            if rows > 0:
                break
            print("Количество строк должно быть положительным.")
        except ValueError:
            print("Введите целое число.")

    while True:
        try:
            columns = int(input("Количество столбцов: "))
            if columns > 0:
                break
            print("Количество столбцов должно быть положительным.")
        except ValueError:
            print("Введите целое число.")

    matrix = []

    for index in range(rows):
        while True:
            try:
                row = [
                    int(part)
                    for part in input(
                        f"Введите {columns} чисел для строки {index + 1}: "
                    ).split()
                ]

                if len(row) != columns:
                    print(f"Нужно ввести ровно {columns} чисел.")
                    continue

                matrix.append(row)
                break

            except ValueError:
                print("Введите только целые числа.")

    return matrix


def print_matrix(matrix):
    for row in matrix:
        print(*row)


def main():
    print("Лабораторная работа 9")
    print("Вложенные списки и таблицы")

    matrix = input_matrix()

    print("\nИсходная матрица:")
    print_matrix(matrix)

    print("\nСуммы строк:", row_sums(matrix))
    print("Суммы столбцов:", column_sums(matrix))

    while True:
        try:
            size = int(input("\nВведите размер диагонального узора: "))
            if size > 0:
                break
            print("Размер должен быть положительным.")
        except ValueError:
            print("Введите целое число.")

    print("\nДиагональный узор:")
    print_matrix(diagonal_pattern(size))

    new_matrix = transform(matrix)

    print("\nПреобразованная матрица (вариант 1):")
    print_matrix(new_matrix)

    print("\nИсходная матрица:")
    print_matrix(matrix)


if __name__ == "__main__":
    main()
