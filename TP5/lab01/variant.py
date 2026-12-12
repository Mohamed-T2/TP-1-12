# variant.py : Mots contenant la lettre "р" (variante 7)

# --- Saisie ---
text = input("Entrez un texte : ")

count = 0

# --- Traitement de chaque mot ---
for word in text.split():
    cleaned = word.strip(".,!?;:").lower()
    if cleaned == "":
        continue  # on ignore les mots devenus vides
    if "р" in cleaned:
        print(cleaned)
        count += 1

# --- Résultat final ---
if count == 0:
    print("Нет совпадений")
print(f"Количество: {count}")