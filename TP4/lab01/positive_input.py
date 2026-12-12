# positive_input.py : Saisie répétée jusqu'à un nombre positif

# --- Première saisie ---
number = int(input("Entrez un entier positif : "))
rejected = 0

# --- Répéter tant que le nombre n'est pas positif ---
while number <= 0:
    rejected += 1
    number = int(input("Ce n'est pas positif. Réessayez : "))

# --- Affichage ---
print(f"Квадрат: {number ** 2}")
print(f"Отклонено попыток: {rejected}")