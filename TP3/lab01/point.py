# point.py : Point dans un rectangle

# --- Saisies ---
x = float(input("Coordonnée x : "))
y = float(input("Coordonnée y : "))

# --- Vérification ---
if 0 <= x <= 5 and 0 <= y <= 3:
    print("Внутри или на границе")
else:
    print("Снаружи")