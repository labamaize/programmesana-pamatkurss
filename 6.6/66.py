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


with open("66_highscore.csv", "a", encoding="utf-8") as fails:
    fails.write(f"{vards},{punkti}\n")

rezultati = []

with open("66_highscore.csv", "r", encoding="utf-8") as fails:
    for rinda in fails:
        sadalita_rinda = rinda.strip().split(",")
        rezultati.append({"vards": sadalita_rinda[0], "punkti": int(sadalita_rinda[1])})

rezultati.sort(key=lambda x: x["punkti"], reverse=True)
for ieraksts in rezultati[:5]:
    print(f"{ieraksts['vards']}: {ieraksts['punkti']}")