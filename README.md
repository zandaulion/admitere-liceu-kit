# Admitere Liceu Kit 🎓

Ghiduri în română, agregate istorice și scripturi Python opționale pentru
organizarea opțiunilor de admitere la liceu în București. Poți citi ghidurile
fără programare și le poți folosi cu un asistent AI.

**[Descarcă pachetul de început — 10 decembrie 2026](https://github.com/zandaulion/admitere-liceu-kit/releases/download/v2026.12.10.2/Admitere-Liceu-Kit-2026-12-10.2.zip)**
· [Note și SHA-256](https://github.com/zandaulion/admitere-liceu-kit/releases/tag/v2026.12.10.2)

Dezarhivează ZIP-ul și deschide [START.html](START.html) în browser. Pagina
explică ordinea de citire și conținutul; nu încarcă date și nu cere instalare.
Ghidurile `.md` se pot citi într-un editor de text.

## Începe aici

1. Citește [00_CITESTE_MAI_INTAI.md](00_CITESTE_MAI_INTAI.md).
2. În timpul anului școlar, folosește [02_ANUL_PREGATITOR.md](02_ANUL_PREGATITOR.md).
3. Pentru analiza opțiunilor, transmite unui asistent AI
   [01_PROMPT_COMPLET_PENTRU_AI.md](01_PROMPT_COMPLET_PENTRU_AI.md).
4. Copiază șabloanele din [modele/](modele/) într-un folder privat. Sunt
   sintetice și nu reprezintă o fișă oficială de înscriere.

## Reguli și surse pentru 2027

**Regulile 2027 sunt finale** (verificat pe 10 decembrie 2026):

- metodologia: **OMEC nr. 5.830/2026**, publicat în Monitorul Oficial pe 2 decembrie 2026;
- calendarul: **OMEC nr. 5.831/2026**, publicat pe 26 octombrie 2026;
- Evaluarea Națională: **OMEC nr. 5.815/2026**, cu examenele pe 22, 24 și 25 iunie 2027.

**Nu există concurs propriu al liceelor pentru 50% din locuri.** Prevederea a fost
scoasă din lege în septembrie 2026. Admiterea se face prin repartizare
computerizată după media la Evaluarea Națională. Opțiunile se completează pe
12–16 și 19 iulie 2027, repartizarea este pe 22 iulie, iar dosarul se depune pe
23–27 iulie. Încă lipsesc oferta de locuri și broșura ISMB, care apare pe 5 mai 2027.
Vezi [SURSE_2027.md](SURSE_2027.md) pentru calendarul complet și ce nu se știe încă.

## Ce conține ZIP-ul

| Conținut | Scop și limite |
| --- | --- |
| Trei ghiduri și lista surselor | Pregătire, comparație și verificarea opțiunilor |
| [modele/](modele/) | CSV-uri pentru opțiuni și termene; JSON-uri sintetice pentru simulator |
| [date_istorice/](date_istorice/) | **Praguri oficiale complete 2025 și 2026** (toate codurile, cu locuri ocupate; 2024 unde se potrivește), **ierarhia completă 2024–2026**, rate oficiale BAC 2024–2026 pentru 99 de licee, seria BAC PlusEdu 2018–2026 pentru 82 de licee și agregate CES 2024–2026 |
| [scripturi/](scripturi/) | Extragere PDF, interpolare și simulare exploratorie |
| [SCRIPTURI.md](SCRIPTURI.md) | Instalare și exemple offline; Python 3.12+ doar pentru scripturi |
| [DISTRIBUTIE.md](DISTRIBUTIE.md) | Conținut, reproducerea arhivei și verificarea SHA-256 |

Datele istorice sunt context, nu predicții sau coduri de înscriere pentru 2027.
CES are acoperire incompletă; [proveniența și limitele](date_istorice/README.md)
fac parte din pachet. Testele structurale nu verifică independent fiecare valoare.

**Noutăți în date (10 decembrie 2026):** pragurile provin acum din tabelele
oficiale ale repartizării de pe [admitere.edu.ro](https://admitere.edu.ro/), nu din
extragerea PDF. Aceasta avea 71 de nume de liceu greșite și 62 de praguri lipsă.
Ierarhia completă și ratele BAC sunt calculate din
[datele deschise ale Ministerului](https://data.gov.ro/organization/ministerul-educatiei)
(CC BY 4.0). În 2026, 144 din 424 de clase nu s-au umplut în prima etapă: acolo
ultima medie nu este un prag. Codurile au fost renumerotate în 2026, iar
coloana portalului „ultima medie din anul anterior” pentru 2026 este greșită.
Detalii în [date_istorice/README.md](date_istorice/README.md).

**Nu sunt incluse în ZIP:** PDF-ul și XLSX-ul originale și generatorul istoric CES.
Nu încărca fișiere cu candidați ori documente personale în Issues sau într-un chat.

## Confidențialitate

Lucrează cu o zonă aproximativă pentru navetă. Păstrează local adresele exacte,
codul candidatului, documentele de identitate și certificatele CES. Nu încărca
dosare personale în chat sau în Issues. Pentru suport, folosește exemple fictive.
Modelul de simulare nu are nevoie de nume sau de codul real al candidatului.

## Licență

Codul și documentația originale sunt distribuite sub
**GNU GPL versiunea 3 sau orice versiune ulterioară (GPL-3.0-or-later)**;
vezi [LICENSE](LICENSE). Datele și documentele provenite din surse terțe își
păstrează drepturile aplicabile; includerea lor nu le relicențiază automat.

## In English

Romanian-language starter pack for Bucharest high-school admissions planning.
Download the dated ZIP, extract it and open `START.html`. It includes guides,
synthetic templates, the final 2027 rules and calendar (orders 5.830 and 5.831/2026; no
school-run entrance exam), complete official 2025–2026 cut-off averages per class, the full
2024–2026 Bucharest exam ranking and official 2024–2026 BAC pass rates, plus optional Python
tools. Current official rules take precedence; model results are not admission probabilities.
[Public overview](https://zandaulion.com/admitere.html).

## Support and contributions

Use Issues for reproducible bugs or corrections. Include the release date,
official source URL/year and the affected aggregate field or paragraph. Use
synthetic examples and exclude applicant records, contact details and credentials.
Keep changes focused and update the affected documentation. Security-sensitive
reports should follow [SECURITY.md](SECURITY.md).
