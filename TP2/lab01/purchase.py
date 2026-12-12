# purchase.py : Coût d'un achat et monnaie rendue

# --- Saisies ---
price = int(input("Prix d'un cahier (руб.) : "))
count = int(input("Quantité : "))
paid = int(input("Somme remise (руб.) : "))

# --- Calculs ---
cost = price * count
change = paid - cost

# --- Affichage ---
print(f"Стоимость: {cost} руб.")
print(f"Сдача: {change} руб.")