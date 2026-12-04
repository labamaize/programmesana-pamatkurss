import csv

pasaules_karte = {}
visi_id = []

with open('uzdevumi/63_pasaule.csv', mode='r', encoding='utf-8') as f:
    lasitajs = csv.DictReader(f)

    for rinda in lasitajs:
        print(repr(rinda['id']))
        id_skaitlis = int(rinda['id'].strip())
        pasaules_karte[id_skaitlis] = rinda
        visi_id.append(id_skaitlis)
        print(f"ID: {id_skaitlis} | Vieta: {rinda['teksts']}")
        print(f"Apraksts: {rinda['teksts'][:30]}...")
        print("-" * 20)
print(pasaules_karte[2]['teksts'])
print(len(pasaules_karte))

solis = 0
for rinda in visi_id:
    solis += 1
    if rinda == 3:
        print("Ir 3")
        print(solis)

print(pasaules_karte[3])
#saraksti ir sakārtoti, vārdnīcas nevienmēr