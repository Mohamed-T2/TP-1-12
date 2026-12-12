# statistics.py : Statistiques d'un flux de nombres (sans liste)

# --- Saisies ---
n = int(input("Nombre de valeurs n : "))

# Premier nombre : il initialise somme, compteur et maximum
first = int(input("Nombre 1 : "))
total = first
maximum = first
if first > 0:
    positive_count = 1
else:
    positive_count = 0

# --- Les n - 1 nombres restants ---
for index in range(2, n + 1):
    number = int(input(f"Nombre {index} : "))
    total += number
    if number > 0:
        positive_count += 1
    if number > maximum:
        maximum = number

# --- Affichage ---
print(f"Сумма: {total}")
print(f"Положительных: {positive_count}")
print(f"Максимум: {maximum}")