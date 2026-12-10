# Date istorice — proveniență și limite

Aceste agregate acoperă Bucureștiul și anii indicați, nu oferta 2027.
Păstrează anul și ruta lângă fiecare prag. Niciun fișier nu conține rânduri
individuale de candidați.

## Ediția 10 decembrie 2026: date oficiale complete

| Fișier | Conținut | Sursă |
| --- | --- | --- |
| `praguri_oficiale_2025_2026.json` | **Toate cele 424 de coduri din 2026** și cele 346 din 2025: liceu, cod SIIIR, specializare, profil, filieră, limbă, bilingv, dual, locuri, locuri ocupate și **ultima medie de admitere**. Codurile din 2026 au și media 2025 și 2024 a aceleiași clase, unde potrivirea este sigură | Tabelele „Specializări” ale portalului [admitere.edu.ro](https://admitere.edu.ro/), repartizarea computerizată din 2025 și 2026 |
| `praguri_oficiale_2026.csv` | Același tabel pentru 2026, pentru Excel/LibreOffice | Idem |
| `ierarhie_completa_2024_2026.json` | Pentru fiecare medie de la Evaluarea Națională: numărul de candidați din București și prima/ultima poziție în ierarhie. **Toată ierarhia**, nu doar eșantioane | Datele deschise ale Ministerului pe [data.gov.ro](https://data.gov.ro/dataset/rezultate_evaluare_2026) (CC BY 4.0), 2024–2026 |
| `bac_oficial_2024_2026.json` | Rata de promovare la BAC (sesiunea iunie, promoția curentă) pentru **99 de licee** din București, 2024–2026 | Datele deschise ale Ministerului pe [data.gov.ro](https://data.gov.ro/dataset/rezultate_bacalaureat_2026) (CC BY 4.0) |
| `generare_din_date_oficiale.py` | Generatorul celor patru fișiere de mai sus | — |

Datele au fost descărcate pe 10 decembrie 2026.

### Pragurile 2025 și 2026

- **Ce este „ultima medie”:** media ultimului candidat admis prin repartizarea
  computerizată din **prima etapă**, pe locurile generale. Nu include etapa a II-a,
  redistribuirile, locurile CES sau pentru romi și nici clasele cu probe de
  aptitudini (acestea nu apar în tabel).
- **Clasele care nu s-au umplut** (`ocupate < locuri`): în 2026 au fost **144 din
  424**. Acolo „ultima medie” este media celui mai slab admis, nu un prag: oricine
  a pus opțiunea ar fi intrat. În 2025 au fost 32 din 346.
- **2026 a avut multe locuri libere:** 17.846 de locuri și 14.715 ocupate în prima
  etapă, față de 16.478 și 15.551 în 2025. Pentru cele 200 de clase pline în 2026
  cu corespondent în 2025, mediana scăderii ultimei medii este **0,36 puncte**.
- **Codurile s-au schimbat în 2026.** Coloana portalului „ultima medie din anul
  anterior” pentru 2026 este greșită: leagă codurile, care au fost renumerotate,
  și atașează mediile altor licee. Nu am folosit-o. Media 2025 este legată aici
  după codul SIIIR al liceului, specializare, limba de predare și limba bilingvă.
  Așa se potrivesc 214 din cele 424 de coduri. Restul sunt clase noi sau cu
  denumiri schimbate, mai ales la filiera tehnologică.
- **Verificare:** media 2025 obținută astfel coincide cu `prag_2025` din broșura
  ISMB 2026 la toate cele 208 coduri comparabile.
- **Media 2024** provine din coloana „anul anterior” a tabelului 2025 (codurile
  nu s-au schimbat între 2024 și 2025; corelația cu 2025 este 0,97). Nu am găsit
  tabelul 2024 complet, deci nu am putut verifica valoare cu valoare.
- În 2025, la codul 344 au fost admiși 79 de candidați pe 78 de locuri: egalitatea
  totală pe ultimul loc duce la admiterea tuturor.

### Ierarhia completă

Candidații sunt incluși după codul SIIIR al școlii de proveniență (prefix 40 =
București). Numărul cu medie: **16.566 (2024), 17.307 (2025), 15.422 (2026)**.
Comparate cu ancorele vechi din indexul portalului, 90 din 93 (2025) și 83 din 84
(2026) cad exact în blocul calculat; celelalte diferă cu 1–3 poziții.

Pozițiile sunt intervale: candidații cu aceeași medie sunt departajați oficial
după media V–VIII și notele la probe, informație nefolosită aici. Exemplu: ultima
poziție cu media ≥ 9,00 a fost 4.103 (2024), 5.119 (2025) și 4.003 (2026).
Diferențele dintre ani vin din mărimea și rezultatele generației.

### BAC oficial

`prezenti` = promovați + nepromovați; `rata_promovare_%` = promovați / prezenți.
Absenții și eliminații sunt numărați separat. `medie_promovati` este media
candidaților promovați (cei respinși nu au medie în datele deschise). Sunt incluse
toate formele de învățământ ale liceului, numai promoția curentă. Liceele cu sub
10 candidați prezenți într-un an nu sunt publicate pentru acel an. Numele vin din
portalul de admitere, așa că liceele fără clasă a IX-a în repartizarea
computerizată (de exemplu cele particulare) lipsesc.

Ratele coincid cu cele PlusEdu pentru cele 82 de licee comune (mediana
diferenței este 0). Media PlusEdu este însă calculată altfel, incluzând și
candidații respinși, deci **nu compara `medie_promovati` cu `medie_bac`**.

## Seturi păstrate din edițiile anterioare

| Fișier | Conținut și limite |
| --- | --- |
| `bac_istoric_licee.json`, `bac_provenienta.json` | Medii și rate BAC 2018–2026 pentru 82 de licee, din tabelele PlusEdu/BacPlus, verificate pe 21 octombrie 2026. Seria mai lungă; vezi mai jos |
| `ces_praguri_2024_2025_2026.json` | Praguri și numărători CES din listele ISMB; acoperire incompletă |
| `praguri_2025_din_brosura2026.json` | **Înlocuit** de `praguri_oficiale_2025_2026.json`. Extracția din PDF are 71 de rânduri în care în locul numelui liceului apare alt text din tabel („OBSERVAŢII”, „NATURALE ŞI PROTECŢIA”) și 62 de praguri lipsă. Păstrat pentru compatibilitate cu scripturile vechi |
| `ierarhie_ancore_2025_2026.json` | **Înlocuit** de `ierarhie_completa_2024_2026.json`. 93/84 de eșantioane |

### Agregate CES și acoperire incompletă

| An | Rânduri parsate | Admiși parsați | Nerepartizați parsați | Rată în set |
| --- | ---: | ---: | ---: | ---: |
| 2024 | 454 | 451 | 3 | 99,3% |
| 2025 | 550 | 544 | 6 | 98,9% |
| 2026 | 730 | 548 | 182 | 75,1% |

Acestea sunt totalurile **extrase**, nu totalurile oficiale complete (2026: 730
din 737 de înregistrări). Rânduri ratate pot face pragul minim calculat prea mare.
Listele CES ISMB conțin rânduri individuale și nu au fost reprocesate în această
ediție. Nu încerca să identifici candidați din grupuri mici.

### Istoricul BAC PlusEdu

Setul vechi avea 654 de înregistrări, cu 96 de medii peste 10 din cauza unei
coloane greșite. Pe 21 octombrie 2026 a fost refăcut din coloana „Medie Bac”,
cu verificarea numelui fiecărui liceu: 82 de licee × 9 ani (2018–2026) = 738 de
înregistrări. Valorile sunt cele afișate de sursă la acea dată și exclud
absolvenții din promoțiile anterioare. `generare_bac_din_bacplus.py` îl reface.

## Fișiere numai în depozit, nu în ZIP

`brosura_2026_originala.pdf`, `locuri_libere_2026.xlsx` și
`generare_ces_din_pdf.py` sunt documente și unelte istorice. Ia documentele
curente direct de la ISMB.

Datele publice ale Ministerului sunt sub licența CC BY 4.0 (sursa: Ministerul
Educației și Cercetării). Celelalte surse terțe își păstrează drepturile aplicabile.
Licența GPL a codului original nu relicențiază materialele terților.
