# variant.py : Nombres non multiples de 3 (variante 7)

# --- Saisie : une ligne de nombres séparés par des espaces ---
line = input("Entiers séparés par des espaces : ")

numbers = []
for part in line.split():
    numbers.append(int(part))

# --- Sélection : nouvelle liste, ordre d'origine conservé ---
selected = []
for number in numbers:
    if number % 3 != 0:
        selected.append(number)

# --- Affichage ---
print(f"Выборка: {selected}")
print(f"Количество: {len(selected)}")
print(f"Сумма: {sum(selected)}")
print(f"Отсортированная копия: {sorted(selected)}")