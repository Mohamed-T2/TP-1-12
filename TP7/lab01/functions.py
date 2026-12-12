# functions.py : fonctions du TP 7 (aucun input() ni print() ici)


def sum_digits(number):
    """Renvoyer la somme des chiffres de la valeur absolue d'un entier."""
    remaining = abs(number)
    total = 0
    while remaining > 0:
        total += remaining % 10
        remaining //= 10
    return total


def average(numbers):
    """Renvoyer la moyenne d'une liste, ou None si elle est vide."""
    if len(numbers) == 0:
        return None
    return sum(numbers) / len(numbers)


def normalize_text(text):
    """Renvoyer le texte en minuscules, avec des espaces normalisés."""
    return " ".join(text.lower().split())


def select_numbers(numbers, threshold):
    """Renvoyer une nouvelle liste des valeurs différentes du seuil."""
    selected = []
    for number in numbers:
        if number != threshold:
            selected.append(number)
    return selected