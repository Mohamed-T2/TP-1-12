# collections_lab.py : dictionnaires, ensembles et tuples


def word_counts(text):
    """Renvoyer un dictionnaire mot -> nombre d'occurrences."""
    counts = {}
    for raw_word in text.lower().split():
        word = raw_word.strip(".,!?;:")
        if word == "":
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


def print_word_counts(counts):
    """Afficher les paires mot : nombre, par ordre alphabétique."""
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")