# palindrome.py : Vérification d'un palindrome

# --- Saisie ---
text = input("Entrez un texte : ")

# --- Nettoyage : minuscules et sans espaces ordinaires ---
cleaned = text.lower().replace(" ", "")

# --- Vérification ---
if cleaned == "":
    print("Нет текста")
elif cleaned == cleaned[::-1]:
    print("Палиндром")
else:
    print("Не палиндром")