import csv

visi_id = []

with open('uzdevumi/62_pasaule.csv', mode='r', encoding='utf-8') as f:
    lasitajs = csv.DictReader(f)
    
    for rinda in lasitajs:
        print(f"ID: {rinda['id']} | Vieta: {rinda['teksts']}")
        print(f"Apraksts: {rinda['teksts'][:30]}...") # Izvada tikai pirmos 30 burtus
        print("-" * 20)
        visi_id.append(rinda['id'])

with open('uzdevumi/62_pasaule.csv', mode='r', encoding='utf-8') as f:
    lasitajs2 = csv.DictReader(f)
    for rinda in lasitajs2:
        if rinda['merkis_a'] not in visi_id:
            print("Nav")