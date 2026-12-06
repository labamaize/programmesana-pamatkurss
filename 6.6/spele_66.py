import random
import data_66

vards = input("Ievadiet savu vārdu:")

def rezultatu_saglabasana(vards, punkti):
    try:
        with open("66_highscore.csv", "a", encoding="utf-8") as fails:
            fails.write(f"{vards},{punkti}\n")
    except FileNotFoundError:
        with open("66_highscore.csv", "w", encoding="utf-8") as fails:
            fails.write(f"{vards},{punkti}\n")

def jautājumu_izvēle():
    punkti = 0
    nejausi_jautajumi = random.sample(data_66.jautajumi, 5)
    for i in nejausi_jautajumi:
        print(i["teksts"])
        for j, v in enumerate(i["varianti"], 1):
            print(j, v)
        atbilde = int(input("Atbilde: ")) - 1
        if atbilde == i["pareizais"]:
            print("Pareizi!")
            punkti += 1
        else:
            print(f"Nepareizi! Pareizais atbildes variants ir: {i['pareizais'] +1}")
    print(f"{vards}, jūs nopelnījāt {punkti} punktus!")
    rezultatu_saglabasana(vards, punkti)

jautājumu_izvēle()
