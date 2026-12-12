# variant.py : Commande d'un magasin d'électronique (variante 7)

# --- Saisies : commande et client ---
order_title = input("Intitulé de la commande : ")
client_name = input("Nom du client : ")

# --- Saisies : article 1 (câbles) ---
item1_name = input("Article 1 (câbles), nom : ")
quantity1 = int(input("Article 1, quantité : "))
price1 = float(input("Article 1, prix unitaire (руб.) : "))

# --- Saisies : article 2 (adaptateurs) ---
item2_name = input("Article 2 (adaptateurs), nom : ")
quantity2 = int(input("Article 2, quantité : "))
price2 = float(input("Article 2, prix unitaire (руб.) : "))

# --- Saisies : livraison et paiement ---
shipping = float(input("Frais de livraison (руб.) : "))
paid = float(input("Montant payé (руб.) : "))

# --- Calculs ---
cost1 = quantity1 * price1
cost2 = quantity2 * price2
goods_cost = cost1 + cost2
total_cost = goods_cost + shipping
total_units = quantity1 + quantity2
change = paid - total_cost

# --- Affichage ---
print("=== Commande ===")
print(f"Intitulé : {order_title}")
print(f"Client : {client_name}")
print("Название | Количество | Цена | Стоимость")
print(f"{item1_name} | {quantity1} | {price1:.2f} | {cost1:.2f}")
print(f"{item2_name} | {quantity2} | {price2:.2f} | {cost2:.2f}")
print(f"Coût des marchandises : {goods_cost:.2f} руб.")
print(f"Livraison : {shipping:.2f} руб.")
print(f"Total avec livraison : {total_cost:.2f} руб.")
print(f"Nombre total d'unités : {total_units}")
print(f"Montant payé : {paid:.2f} руб.")
print(f"Monnaie rendue : {change:.2f} руб.")