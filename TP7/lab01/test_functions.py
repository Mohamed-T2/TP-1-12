# test_functions.py : vérifications automatiques
from functions import average, normalize_text, select_numbers, sum_digits

# --- sum_digits ---
assert sum_digits(0) == 0
assert sum_digits(507) == 12
assert sum_digits(-507) == 12
assert sum_digits(5) == 5
assert sum_digits(10) == 1
assert sum_digits(1000) == 1
assert sum_digits(999) == 27
assert sum_digits(-1) == 1
assert sum_digits(-90) == 9

# --- average ---
assert average([]) is None
assert average([2, 4, 6]) == 4
assert average([5]) == 5
assert average([-2, 2]) == 0
assert abs(average([1, 2]) - 1.5) < 1e-9
assert abs(average([1, 2, 4]) - 7 / 3) < 1e-9

# la liste d'origine ne doit pas être modifiée par average
original = [3, 1, 2]
copy_before = original.copy()
average(original)
assert original == copy_before

# --- normalize_text ---
assert normalize_text("  ПРИВЕТ   Мир  ") == "привет мир"
assert normalize_text("   ") == ""
assert normalize_text("") == ""
assert normalize_text("Python") == "python"
assert normalize_text("A  B   C") == "a b c"
assert normalize_text("  Один ") == "один"

# --- select_numbers (variante 7 : valeurs différentes du seuil) ---
assert select_numbers([-5, 0, 2, 5], 2) == [-5, 0, 5]   # exemple de l'énoncé
assert select_numbers([], 2) == []                       # liste vide
assert select_numbers([3, 3, 3], 3) == []                # tout est égal au seuil
assert select_numbers([1, 2, 3], 2) == [1, 3]            # limite et valeurs voisines
assert select_numbers([4, 4, 2, 4], 2) == [4, 4, 4]      # répétitions conservées
assert select_numbers([0, 1, 0], 0) == [1]               # seuil 0
assert select_numbers([5, -1, 7], 10) == [5, -1, 7]      # aucun égal au seuil
assert select_numbers([2], 2) == []                      # un seul élément, égal
assert select_numbers([9, 8, 7], 8) == [9, 7]            # ordre d'origine conservé

# la liste d'origine ne doit pas être modifiée par select_numbers
numbers = [-5, 0, 2, 5]
numbers_before = numbers.copy()
select_numbers(numbers, 2)
assert numbers == numbers_before

print("Базовые проверки пройдены")