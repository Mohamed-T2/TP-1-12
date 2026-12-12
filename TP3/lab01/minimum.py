# minimum.py : Minimum de trois nombres (sans min, max ni tri)

# --- Saisies ---
a = int(input("Premier nombre : "))
b = int(input("Deuxième nombre : "))
c = int(input("Troisième nombre : "))

# --- Recherche du minimum ---
if a <= b and a <= c:
    minimum = a
elif b <= c:
    minimum = b
else:
    minimum = c

# --- Affichage ---
print(f"Минимум: {minimum}")