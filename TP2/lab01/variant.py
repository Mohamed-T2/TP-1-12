# variant.py : Plants et rangées (variante 7)

# --- Saisies ---
total = int(input("Nombre de jeunes plants : "))
capacity = int(input("Nombre de plants par rangée : "))

# --- Calculs ---
full_rows = total // capacity
remainder = total % capacity
min_rows = (total + capacity - 1) // capacity

# --- Affichage ---
print(f"Rangées pleines : {full_rows}")
print(f"Plants restants : {remainder}")
print(f"Nombre minimal de rangées : {min_rows}")