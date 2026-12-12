# positions.py : Tous les indices du maximum

# --- Saisie : une ligne de nombres séparés par des espaces ---
line = input("Entiers séparés par des espaces : ")

numbers = []
for part in line.split():
    numbers.append(int(part))

# --- Traitement ---
if len(numbers) == 0:
    print("Нет данных")
else:
    maximum = max(numbers)

    positions = []
    for index, value in enumerate(numbers):
        if value == maximum:
            positions.append(index)

    print(f"Максимум: {maximum}")
    print(f"Позиции: {positions}")