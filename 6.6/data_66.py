import json

def ielade_jautajumus():
    with open("66_jautajumi.json", "r", encoding="utf-8") as f:
        return json.load(f)

jautajumi = ielade_jautajumus()
print(f"Ielādēti {len(jautajumi)} jautājumi.")
