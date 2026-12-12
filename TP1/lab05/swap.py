# swap.py : Échange de valeurs avec une variable temporaire

# --- Saisies ---
first_room = input("Nom de la première salle : ")
second_room = input("Nom de la deuxième salle : ")

# --- Avant l'échange ---
print("Avant l'échange :")
print(f"Première salle : {first_room}")
print(f"Deuxième salle : {second_room}")

# --- Échange avec une variable temporaire ---
temp = first_room
first_room = second_room
second_room = temp

# --- Après l'échange ---
print("Après l'échange :")
print(f"Première salle : {first_room}")
print(f"Deuxième salle : {second_room}")