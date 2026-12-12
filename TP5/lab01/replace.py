# replace.py : Remplacement des deux-points par des tirets, avec comptage

# --- Saisie ---
text = input("Entrez un texte : ")

# --- Comptage dans le texte d'origine ---
replacements = text.count(":")

# --- Remplacement ---
new_text = text.replace(":", "-")

# --- Affichage ---
print(f"Nombre de remplacements : {replacements}")
print(f"Nouveau texte : {new_text}")