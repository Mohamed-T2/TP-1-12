# normalize.py : Normalisation d'un texte

# --- Saisie ---
text = input("Entrez un texte : ")

# --- Traitement ---
words = text.split()
normalized = " ".join(words)

# --- Affichage ---
print(f"Longueur d'origine : {len(text)}")
print(f"Nouvelle longueur : {len(normalized)}")
print(f"Texte normalisé : {normalized}")
print(f"Nombre de mots : {len(words)}")