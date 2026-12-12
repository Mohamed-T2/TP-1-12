# range_numbers.py : Nombres de a à b inclus, dans les deux sens

# --- Saisies ---
a = int(input("Nombre a : "))
b = int(input("Nombre b : "))

# --- Affichage ---
if a < b:
    for number in range(a, b + 1):
        print(number)
elif a > b:
    for number in range(a, b - 1, -1):
        print(number)
else:
    print(a)