# statistics.py : Statistiques d'une liste d'entiers

# --- Saisie : une ligne de nombres séparés par des espaces ---
line = input("Entiers séparés par des espaces : ")

numbers = []
for part in line.split():
    numbers.append(int(part))

# --- Traitement ---
if len(numbers) == 0:
    print("Нет данных")
else:
    count = len(numbers)
    total = sum(numbers)
    minimum = min(numbers)
    maximum = max(numbers)
    average = total / count

    print(f"Количество: {count}")
    print(f"Сумма: {total}")
    print(f"Минимум: {minimum}")
    print(f"Максимум: {maximum}")
    print(f"Среднее: {average:.2f}")