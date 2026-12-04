import json
from pathlib import Path

data_file = Path(__file__).resolve().with_name("64_scores.json")

top = [{"vards": "Lielais", "punkti": 150}, {"vards": "Drosmīgais", "punkti": 120}, {"vards": "Svarīgais", "punkti": 100}, {"vards": "Mīts", "punkti": 90}]


top.sort(key=lambda x: x["punkti"], reverse=True)
for ieraksts in top[:3]:
    enumerate(ieraksts)
    print(f"{ieraksts['vards']}: {ieraksts['punkti']}")


with data_file.open("w", encoding="utf-8") as f:
    json.dump(top, f, indent=4)

kopa = sum(ieraksts["punkti"] for ieraksts in top)
print(f"Kopā punktu: {kopa}")
videjais = kopa /len(top)
print(f"Vidējais punktu: {videjais:.1f}")






#OTRAIS UZDEVUMS

statistika = {"Mežs": 15, "Ala": 8, "Pils": 3}
for vieta, skaits in statistika.items():
    stabins = "#" * skaits
    print(f"{vieta:10} {stabins}") #:10 dod atkāpes
    
print("Mežs", 15)
procenti = statistika["Mežs"] / sum(statistika.values()) * 100
print(f"Mežs: {procenti:.1f}%")
#Tas nozīmē, ka spēlētāji visvairāk iestrēgst mežā. 
#Varbūt vajag mežu padarīt vieglāku, jo vairāk nekā puse spēlētāju tur iestrēgst.


