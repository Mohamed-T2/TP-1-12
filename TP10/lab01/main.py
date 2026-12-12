
# main.py
# Главная программа лабораторной работы 10

from pathlib import Path

from files_lab import read_matrix, selected_sum
from table import row_sums, column_sums

def read_positive_integer():
    """Запрашивает положительное целое число."""

    while True:
        try:
            number = int(input("Введите положительное целое число: "))

        except ValueError:
            print("Ошибка: введено не целое число.")
            continue

        if number <= 0:
            print("Ошибка: число должно быть больше нуля.")
            continue

        return number

def main():
    folder = Path(__file__).resolve().parent

    matrix_file = folder / "matrix.txt"
    report_file = folder / "report.txt"

    print("Лабораторная работа 10")
    print("Текстовые файлы и обработка ошибок")

    try:
        # Чтение и проверка матрицы
        matrix = read_matrix(matrix_file)

        # Вычисления выполняются только после успешного чтения
        rows = row_sums(matrix)
        columns = column_sums(matrix)
        result = selected_sum(matrix)

        # Формирование отчета
        report = (
            f"Суммы строк: {' '.join(map(str, rows))}\n"
            f"Суммы столбцов: {' '.join(map(str, columns))}\n"
            f"Результат варианта: {result}\n"
        )

        # Запись отчета только после успешной проверки данных
        with open(report_file, "w", encoding="utf-8") as file:
            file.write(report)

        print("\nМатрица успешно прочитана:")
        for row in matrix:
            print(*row)

        print("\n" + report)
        print("Отчет успешно сохранен в report.txt")

    except FileNotFoundError:
        print("Ошибка: файл matrix.txt не найден.")

    except UnicodeError:
        print("Ошибка: неправильная кодировка файла.")

    except ValueError as error:
        print(f"Ошибка формата данных: {error}")

    except OSError as error:
        print(f"Ошибка работы с файлом: {error}")

if __name__ == "__main__":
    main()