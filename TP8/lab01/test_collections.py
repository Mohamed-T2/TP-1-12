# test_collections.py : vérifications automatiques
from collections_lab import word_counts

# --- word_counts ---
assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}
assert word_counts("") == {}
assert word_counts("   ") == {}
assert word_counts("a") == {"a": 1}
assert word_counts("a a a") == {"a": 3}
assert word_counts("Да, да! Нет.") == {"да": 2, "нет": 1}
assert word_counts("(a)") == {"(a)": 1}
assert word_counts("end. end?") == {"end": 2}

print("Проверки word_counts пройдены")