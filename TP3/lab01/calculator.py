# calculator.py : Calculatrice (sans eval)

# --- Saisies ---
a = float(input("Premier nombre : "))
b = float(input("Deuxième nombre : "))
operation = input("Opération (+, -, *, /) : ")

# --- Calcul et affichage ---
if operation == "+":
    print(f"Результат: {a + b:.2f}")
elif operation == "-":
    print(f"Результат: {a - b:.2f}")
elif operation == "*":
    print(f"Результат: {a * b:.2f}")
elif operation == "/" and b == 0:
    print("Деление на ноль запрещено")
elif operation == "/":
    print(f"Результат: {a / b:.2f}")
else:
    print("Неизвестная операция")