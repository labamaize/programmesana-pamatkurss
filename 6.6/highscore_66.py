import spele_66
import data_66

rezultati = []

with open("66_highscore.csv", "r", encoding="utf-8") as fails:
    for rinda in fails:
        sadalita_rinda = rinda.strip().split(",")
        rezultati.append(
            {"vards": sadalita_rinda[0], "punkti": int((sadalita_rinda[1]))}
        )

def sakarto_rezultatus():
    rezultati.sort(key=lambda x: x["punkti"], reverse=True)
    for ieraksts in rezultati[:5]:
        print(f"{ieraksts["vards"]}: {ieraksts["punkti"]}")

sakarto_rezultatus()
