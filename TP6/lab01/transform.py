# transform.py : Remplacer les négatifs par leur valeur absolue

# --- Saisie : une ligne de nombres séparés par des espaces ---
line = input("Entiers séparés par des espaces : ")

numbers = []
for part in line.split():
    numbers.append(int(part))

# --- Construction d'une NOUVELLE liste ---
absolute = []
for number in numbers:
    absolute.append(abs(number))

# --- Affichage ---
print(f"Исходный список: {numbers}")
print(f"Новый список: {absolute}")