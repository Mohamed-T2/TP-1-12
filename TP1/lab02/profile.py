# profile.py : Fiche étudiant

# --- Bloc 1 : saisies ---
last_name = input("Nom de famille : ")
first_name = input("Prénom : ")
group = input("Groupe d'étude : ")
city = input("Ville : ")
age = int(input("Âge (en années) : "))
favorite_subject = input("Matière préférée : ")
study_hours = float(input("Heures d'étude par semaine : "))

# --- Bloc 2 : calculs ---
full_name = first_name + " " + last_name
age_in_4_years = age + 4
hours_4_weeks = study_hours * 4
hours_per_day = study_hours / 7

# --- Bloc 3 : affichage ---
print("=== Fiche étudiant ===")
print(f"Nom complet : {full_name}")
print(f"Groupe : {group}")
print(f"Ville : {city}")
print(f"Matière préférée : {favorite_subject}")
print(f"Âge dans 4 ans : {age_in_4_years}")
print(f"Heures par semaine : {study_hours:.2f}")
print(f"Heures sur 4 semaines : {hours_4_weeks:.2f}")
print(f"Heures par jour (moyenne) : {hours_per_day:.2f}")