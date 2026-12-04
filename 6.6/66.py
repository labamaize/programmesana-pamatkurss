import json
import random


def ielade_jautajumus():
    with open("66_jautajumi.json", "r", encoding="utf-8") as f:
        return json.load(f)


ielade_jautajumus()
jautajumi = ielade_jautajumus()
print(f"Ielādēti {len(jautajumi)} jautājumi.")