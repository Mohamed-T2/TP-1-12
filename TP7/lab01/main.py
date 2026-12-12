# main.py : programme principal (saisies et affichages)
from functions import average, normalize_text, select_numbers, sum_digits


def main():
    # --- Somme des chiffres ---
    number = int(input("Entrez un entier : "))
    print(f"Сумма цифр: {sum_digits(number)}")

    # --- Moyenne d'une liste ---
    line = input("Entiers séparés par des espaces : ")
    numbers = []
    for part in line.split():
        numbers.append(int(part))

    result = average(numbers)
    if result is None:
        print("Нет данных")
    else:
        print(f"Среднее: {result:.2f}")

    # --- Normalisation d'un texte ---
    text = input("Entrez un texte : ")
    print(f"Нормализованный текст: {normalize_text(text)}")

    # --- Variante : sélection selon le seuil ---
    threshold = int(input("Seuil (entier >= 0) : "))
    print(f"Выборка: {select_numbers(numbers, threshold)}")


if __name__ == "__main__":
    main()