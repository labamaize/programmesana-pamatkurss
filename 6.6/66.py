import json
import random

def ielade_jautajumus():
    with open("66_jautajumi.json", "r", encoding="utf-8") as f:
        return json.load(f)

ielade_jautajumus()
jautajumi = ielade_jautajumus()
print(f"Ielādēti {len(jautajumi)} jautājumi.")

vards = input("Ievadiet savu vārdu:")
punkti = 0

nejausi_jautajumi = random.sample(jautajumi, 5)
for i in nejausi_jautajumi:
    print(i["teksts"])
    for j, v in enumerate(i["varianti"], 1):
        print(j, v)
    atbilde = int(input("Atbilde: ")) - 1
    if atbilde == i['pareizais']:
        print("Pareizi!")
        punkti += 1
    else:
        print(f"Nepareizi! Pareizais atbildes variants ir: {i['pareizais'] +1}")
print(f"{vards}, jūs nopelnījāt {punkti} punktus!")






