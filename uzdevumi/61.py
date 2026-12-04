import json

dati = {"Vards": "Meldra", "Punkti": 100, "Materiali": ["Penālis"]}


with open("61_save.json", "w", encoding="utf-8") as f:
    json.dump(dati, f, indent=4)
with open("61_save.json", "r", encoding="utf-8") as f:
    ielade = json.load(f)

print(f"Ielādēts profils: {ielade['Vards']}")


# ar "a" krājas rindas, ar "w" nekrājas.
# "r" uz neesoša faila dod FileNotFoundError.