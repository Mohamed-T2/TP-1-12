# workload.py : Charge de travail académique

# --- Saisies ---
subject1 = input("Nom de la matière 1 : ")
lessons1 = int(input("Nombre de cours par semaine (matière 1) : "))
duration1 = int(input("Durée d'un cours en minutes (matière 1) : "))

subject2 = input("Nom de la matière 2 : ")
lessons2 = int(input("Nombre de cours par semaine (matière 2) : "))
duration2 = int(input("Durée d'un cours en minutes (matière 2) : "))

available_hours = float(input("Temps disponible par semaine (en heures) : "))

# --- Calculs ---
minutes1 = lessons1 * duration1
minutes2 = lessons2 * duration2
total_minutes = minutes1 + minutes2
total_hours = total_minutes / 60
free_hours = available_hours - total_hours
hours_4_weeks = total_hours * 4

# --- Affichage ---
print("=== Charge de travail ===")
print(f"{subject1} : {minutes1} min par semaine")
print(f"{subject2} : {minutes2} min par semaine")
print(f"Charge totale : {total_minutes} min")
print(f"Charge totale : {total_hours:.2f} h")
print(f"Temps libre restant : {free_hours:.2f} h")
print(f"Charge sur 4 semaines : {hours_4_weeks:.2f} h")