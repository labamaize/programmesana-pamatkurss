# Programmēšana-pamatkurss
Autors: **labamaize**
## Kā palaist
- Caur savu termināli
- Slepena otrā opcija

## Licence
Ar MIT ir jānorāda oriģinālais veidotājs, bet kodu var brīvi izmantot.

### 7.1 Ko var automatizēt?

- **Process:**
Telefona foto sakārtošana pēc ekskursijas
- **Ievade:**
120 foto telefonā
- **Izvade:**
Foto datorā mapēs pa dienām

| Nr. | Solis | A/D/N | Kāpēc |
|---|---|---|---|
| 1 | Pieslēdz telefonu pie datora | N | Tas ir jādara cilvēkam |
| 2 | Atver telefona mapi datorā | A | Tā pati mape katru reizi |
| 3 | Izvēlas kuri foto ir izdevušies | N | Cilvēkam pašam jāizvēlas kritēriji |
| 4 | Atrod foto datumus | A | Datumi ir saglabāti foto |
| 5 | Saliek foto mapēs pa dienām | A | Atkārtojas katram foto |

Programma varētu manā vietā izdarīt soli Nr.4, jo dati ir saglabāti katram foto.

Programmu, kas pārvieto failus, vispirms palaiž ar TIKAI_PARADIT = True, jo vispirms vajag pārbaudīt, pirms kaut ko palaiž pa īstam.

Bez pārbaudes exists() mana programma dzēš veco failu, to aizstājot ar jauno, kuram tāds pats nosaukums.