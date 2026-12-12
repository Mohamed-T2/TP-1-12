# time_parts.py : Conversion de secondes en heures, minutes, secondes

# --- Saisie ---
total_seconds = int(input("Nombre de secondes : "))

# --- Calculs ---
hours = total_seconds // 3600
remaining_seconds = total_seconds % 3600
minutes = remaining_seconds // 60
seconds = remaining_seconds % 60

# --- Affichage ---
print(f"{hours} ч {minutes} мин {seconds} с")