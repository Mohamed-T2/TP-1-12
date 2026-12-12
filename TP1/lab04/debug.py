# debug.py : Recherche et correction des erreurs

# --- Fragment A ---
# Erreur d'origine : print(first + second) donnait "23" (concaténation de textes)
first = "2"
second = "3"
print("Type avant :", type(first), type(second))
first_number = int(first)
second_number = int(second)
print("Type après :", type(first_number), type(second_number))
print("Fragment A, somme :", first_number + second_number)

# --- Fragment B ---
# Erreur d'origine : age restait un texte, donc age + 1 provoquait un TypeError
age_text = input("Возраст: ")
print("Type avant :", type(age_text))
age = int(age_text)
print("Type après :", type(age))
print("Fragment B, âge dans un an :", age + 1)

# --- Fragment C ---
# Erreur d'origine : la division s'exécutait avant l'addition
first = 4
second = 7
third = 10
average = (first + second + third) / 3
print("Fragment C, moyenne :", average)