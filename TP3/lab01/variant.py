# variant.py : Pourcentage de livre lu (variante 7)

# --- Saisie ---
value = int(input("Pourcentage lu (0 à 100) : "))

# --- Catégorie ---
if value < 0 or value > 100:
    print("Ошибка диапазона")
elif value <= 9:
    print("Начало")
elif value <= 89:
    print("Чтение")
else:
    print("Почти готово")