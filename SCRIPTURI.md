# Scripturi Python opționale

Citirea ghidurilor și completarea CSV-urilor nu cer Python. Pentru scripturi:
Python **3.12+**, mediu virtual și dependențele fixate în `requirements.txt`.
Comenzile se rulează din folderul pachetului dezarhivat.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripturi/simulare_repartizare.py modele/coduri-demo.json modele/fisa-demo.json 2
```

Pe Windows, activează mediul cu `.venv\Scripts\Activate.ps1` în PowerShell.
Exemplul folosește doar școli fictive și poziția 2. Procentul afișat este o
frecvență în model, nu o probabilitate reală de admitere. `sigma` nu este estimat;
compară rezultatele pe scenarii, nu doar media lor.

## Extragerea unei broșuri

Descarcă separat PDF-ul public pentru anul dorit de la ISMB. Folosește un PDF
cu strat de text și, de exemplu, salvează-l drept `brosura.pdf`:

```bash
python scripturi/parse_brosura.py brosura.pdf coduri.json
```

Compară codurile, numărul de rânduri și totalurile cu PDF-ul. Formatul poate fi
diferit de cel testat; aplică erata separat. Extractorul a fost testat pe broșura
2026. Broșura 2025 are fonturi cu codificare nestandard și nu poate fi citită.
Dacă broșura 2027 nu se extrage corect, completează tabelul manual din PDF.

Ieșirea extractorului (și intrarea simulatorului) folosește câmpurile `scoala`,
`specializare`, `total`, `media`. Agregatele istorice au alte câmpuri și **nu
sunt direct interschimbabile**. Pentru a rula simularea pe pragurile oficiale 2026:

```python
import json
date = json.load(open("date_istorice/praguri_oficiale_2025_2026.json"))["2026"]
coduri = {cod: {"scoala": r["liceu"], "specializare": r["specializare"],
                "total": r["locuri"], "media": r["ultima_medie"]}
          for cod, r in date.items()}
json.dump(coduri, open("coduri-2026.json", "w"), ensure_ascii=False, indent=1)
```

Aceasta este oferta **din 2026**, nu din 2027. Clasele neumplute au o „ultimă
medie” care nu este un prag, iar simularea le va trata ca praguri.

## Ierarhie

`scripturi/ierarhie.py` include funcțiile offline `nota_la_pozitie` și
`pozitie_la_nota`. `ancore_din_distributie` transformă ierarhia completă într-o
listă pentru aceste funcții:

```python
import json, sys
sys.path.insert(0, "scripturi")
from ierarhie import ancore_din_distributie, pozitie_la_nota, nota_la_pozitie
date = json.load(open("date_istorice/ierarhie_completa_2024_2026.json"))
a25 = ancore_din_distributie(date["2025"]["distributie"])
a26 = ancore_din_distributie(date["2026"]["distributie"])
poz = pozitie_la_nota(a25, 9.0)        # ultima poziție cu 9,00 în 2025
print(poz, nota_la_pozitie(a26, poz))  # nota de la aceeași poziție în 2026
```

Rezultatul compară poziții, nu prezice praguri.
Comenzile `curba` și `cauta` accesează portalul online al anului afișat acolo;
formatul și disponibilitatea lui se pot schimba. `cauta` poate traversa multe
pagini și afișează rezultate individuale: preferă căutarea manuală locală și nu
publica ieșirea. Testele pachetului folosesc exclusiv date sintetice, fără rețea.

## Istoricul BAC

`date_istorice/bac_istoric_licee.json` conține 738 de rânduri de școală/an,
verificate față de tabelele publice PlusEdu la data din
[bac_provenienta.json](date_istorice/bac_provenienta.json). Fișierul cu proveniența
indică pagina exactă a fiecăruia dintre cele 82 de licee.

Pentru a reface setul de date pe rețea, din folderul pachetului:

```bash
python date_istorice/generare_bac_din_bacplus.py \
  --output bac-refacut.json --provenance bac-surse-refacute.json --errors bac-erori.json
```

Generatorul verifică antetele tabelului, identitatea școlii, anii și intervalele
valorilor; dacă pagina se schimbă sau o școală nu se potrivește, raportează
eroarea și iese cu cod nenul. Nu publica rezultatele fără o nouă verificare.
Setul este limitat la liceele deja prezente în versiunea anterioară, nu la
întreaga ofertă. PDF-ul și XLSX-ul istorice și generatorul CES nu sunt în ZIP.
Vezi [date_istorice/README.md](date_istorice/README.md).

## Datele oficiale

`date_istorice/generare_din_date_oficiale.py` reface pragurile, ierarhia și BAC-ul
oficial. Are nevoie de `openpyxl` (`python -m pip install openpyxl`) și de fișiere
descărcate manual:

- de pe portalul de admitere, pentru 2025 și 2026:
  `https://admitere.edu.ro/<an>/repartizare/B/data/specialization.json`, tabelul
  agregat „Specializări”, nu lista candidaților;
- de pe [data.gov.ro](https://data.gov.ro/organization/ministerul-educatiei):
  „Rezultate la Evaluarea Națională” și „Rezultate Bacalaureat sesiunea 1”
  pentru 2024, 2025 și 2026.

```bash
python date_istorice/generare_din_date_oficiale.py \
  --spec spec2025.json spec2026.json \
  --en en2024.xlsx en2025.xlsx en2026.xlsx \
  --bac bac2024.xlsx bac2025.xlsx bac2026.xlsx --output refacut
```

Fișierele de intrare conțin rânduri anonimizate pe candidat. Generatorul scrie
numai agregate. Nu publica fișierele de intrare și nu le încărca în Issues.
Portalul de admitere poate fi inaccesibil din afara României.
