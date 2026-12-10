#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build school-level aggregates for Bucharest from official public data.

Three outputs, all aggregates (no applicant rows are written):

* praguri  - last admitted average per class code, 2025 and 2026, from the
             "Specializări" tables of the admitere.edu.ro allocation portal;
* ierarhie - number of Bucharest candidates at each Evaluarea Națională
             average, 2024-2026, from the Ministry's open data (data.gov.ro);
* bac      - June-session BAC pass rate per Bucharest high school, current
             cohort only, 2024-2026, from the Ministry's open data.

The download step is manual (see SCRIPTURI.md). Reading XLSX needs openpyxl,
which is imported only when an XLSX file is actually read.
"""
import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path

BUCHAREST_PREFIX = "40"      # SIIIR codes of Bucharest units start with 40
MIN_BAC_CANDIDATES = 10      # smaller school/year cells are not published
BAC_COHORT = {2024: "2023-2024", 2025: "2024-2025", 2026: "2025-2026"}


def _number(value):
    if value in (None, "", "-"):
        return None
    number = float(str(value).replace(",", "."))
    if not 0 <= number <= 10:
        raise ValueError("average out of range: %r" % value)
    return round(number, 2)


def _key(row):
    """School + specialisation + teaching language + bilingual language."""
    return (row["lc"], row["sp"], row["lp"], row["lb"])


def praguri(spec_2025, spec_2026):
    """Join the 2025 and 2026 portal tables.

    The 2026 portal column "ultima medie din anul anterior" is not used: it
    joins on class codes, which were renumbered in 2026, so it attaches other
    schools' averages. The previous year is joined here on school SIIIR code,
    specialisation and languages instead, and left empty when that is
    ambiguous. The 2025 table's own previous-year column (2024) is kept,
    because the codes did not change between 2024 and 2025.
    """
    def row(r, prev_label, prev_value):
        locuri, ocupate = int(r["nlt"]), int(r["nlo"])
        # Occupied may exceed offered seats by a few: candidates tied on every
        # criterion for the last seat are all admitted (2025, code 344: 79/78).
        if locuri <= 0 or not 0 <= ocupate <= locuri + 5:
            raise ValueError("seat counts out of range for code %s" % r["c"])
        return {
            "liceu": r["l"].strip(), "siiir": r["lc"], "specializare": r["sp"],
            "profil": r["p"], "filiera": r["f"], "limba_predare": r["lp"],
            "bilingv": None if r["lb"] in ("-", "") else r["lb"],
            "dual": r.get("d") == "DA", "locuri": locuri, "ocupate": ocupate,
            "ultima_medie": _number(r["um"]), prev_label: prev_value,
        }

    groups = defaultdict(list)
    for r in spec_2025:
        groups[_key(r)].append(r)
    out_2025, out_2026 = {}, {}
    for r in spec_2025:
        if r["c"] in out_2025:
            raise ValueError("duplicate 2025 code %s" % r["c"])
        out_2025[r["c"]] = row(r, "ultima_medie_2024", _number(r.get("uma")))
    for r in spec_2026:
        if r["c"] in out_2026:
            raise ValueError("duplicate 2026 code %s" % r["c"])
        match = groups.get(_key(r), [])
        previous = match[0] if len(match) == 1 else None
        record = row(r, "ultima_medie_2025", _number(previous["um"]) if previous else None)
        record["ultima_medie_2024"] = _number(previous.get("uma")) if previous else None
        record["cod_2025"] = previous["c"] if previous else None
        out_2026[r["c"]] = record
    return {"2025": out_2025, "2026": out_2026}


def ierarhie(rows):
    """Distribution of averages for Bucharest candidates.

    rows: iterable of (siiir, average) tuples. Returns the count at each
    average and the first/last rank of that block (ties are not broken here;
    the official order uses the grade 5-8 average and then the exam grades).
    """
    counts, missing = Counter(), 0
    for siiir, average in rows:
        if not str(siiir).strip().startswith(BUCHAREST_PREFIX):
            continue
        try:
            value = _number(average)
        except ValueError:
            value = None
        if value is None:
            missing += 1
        else:
            counts[value] += 1
    table, rank = [], 0
    for value in sorted(counts, reverse=True):
        table.append([value, counts[value], rank + 1, rank + counts[value]])
        rank += counts[value]
    return {"candidati_cu_medie": rank, "fara_medie": missing, "distributie": table}


def bac(rows, cohort):
    """Pass rate per Bucharest high school for one June session.

    rows: iterable of dicts with keys siiir, promotie, status, medie.
    Only the current cohort (promotie == cohort) is counted, like the
    Ministry's school statistics. The rate is passed / (passed + failed);
    absent and eliminated candidates are counted separately.
    """
    cells = defaultdict(lambda: Counter())
    sums = defaultdict(float)
    for r in rows:
        siiir = str(r["siiir"]).strip()
        if not siiir.startswith(BUCHAREST_PREFIX) or r["promotie"] != cohort:
            continue
        status = str(r["status"]).strip().lower()
        kind = ("absenti" if status.startswith("absent") else
                "eliminati" if status.startswith("elimin") else
                "promovati" if status.startswith("promovat") else "nepromovati")
        cells[siiir][kind] += 1
        if kind == "promovati":
            sums[siiir] += _number(r["medie"])
    out = {}
    for siiir, c in cells.items():
        graded = c["promovati"] + c["nepromovati"]
        if graded < MIN_BAC_CANDIDATES:
            continue
        out[siiir] = {
            "prezenti": graded, "promovati": c["promovati"],
            "absenti": c["absenti"], "eliminati": c["eliminati"],
            "rata_promovare_%": round(100 * c["promovati"] / graded, 1),
            "medie_promovati": round(sums[siiir] / c["promovati"], 2) if c["promovati"] else None,
        }
    return out


def _xlsx_rows(path, columns):
    import openpyxl  # optional dependency, only for regenerating
    sheet = openpyxl.load_workbook(path, read_only=True).worksheets[0]
    rows = sheet.iter_rows(values_only=True)
    header = [str(h).strip() for h in next(rows)]
    missing = [c for c in columns.values() if c not in header]
    if missing:
        raise ValueError("%s: missing columns %s" % (path, missing))
    index = {name: header.index(col) for name, col in columns.items()}
    for r in rows:
        yield {name: r[i] for name, i in index.items()}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--spec", nargs=2, type=Path, metavar=("SPEC_2025", "SPEC_2026"),
                   help="specialization.json for 2025 and 2026 (Bucharest)")
    p.add_argument("--en", nargs=3, type=Path, metavar=("EN_2024", "EN_2025", "EN_2026"),
                   help="Evaluarea Națională open-data XLSX files")
    p.add_argument("--bac", nargs=3, type=Path, metavar=("BAC_2024", "BAC_2025", "BAC_2026"),
                   help="BAC June-session open-data XLSX files")
    p.add_argument("--output", type=Path, default=Path("."))
    args = p.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    names = {}
    if args.spec:
        data = [json.loads(f.read_text(encoding="utf-8")) for f in args.spec]
        result = praguri(*data)
        for year in ("2025", "2026"):
            for r in result[year].values():
                names[r["siiir"]] = r["liceu"]
        (args.output / "praguri_oficiale_2025_2026.json").write_text(
            json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        with open(args.output / "praguri_oficiale_2026.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["cod_2026", "liceu", "specializare", "profil", "filiera", "limba_predare",
                        "bilingv", "dual", "locuri_2026", "ocupate_2026", "ultima_medie_2026",
                        "cod_2025", "ultima_medie_2025", "ultima_medie_2024"])
            for code, r in sorted(result["2026"].items(), key=lambda kv: int(kv[0])):
                w.writerow([code, r["liceu"], r["specializare"], r["profil"], r["filiera"],
                            r["limba_predare"], r["bilingv"] or "", "da" if r["dual"] else "nu",
                            r["locuri"], r["ocupate"], r["ultima_medie"], r["cod_2025"] or "",
                            r["ultima_medie_2025"] or "", r["ultima_medie_2024"] or ""])
    if args.en:
        result = {}
        for year, path in zip((2024, 2025, 2026), args.en):
            rows = _xlsx_rows(path, {"siiir": "COD SIIIR", "media": "MEDIA"})
            result[str(year)] = ierarhie((r["siiir"], r["media"]) for r in rows)
        (args.output / "ierarhie_completa_2024_2026.json").write_text(
            json.dumps(result, separators=(",", ":")) + "\n", encoding="utf-8")
    if args.bac:
        schools = defaultdict(dict)
        for year, path in zip((2024, 2025, 2026), args.bac):
            rows = _xlsx_rows(path, {"siiir": "Unitate (SIIIR)", "promotie": "Promoție",
                                     "status": "STATUS", "medie": "Medie"})
            for siiir, cell in bac(rows, BAC_COHORT[year]).items():
                schools[siiir][str(year)] = cell
        named = {s: {"liceu": names[s], "ani": years} for s, years in schools.items() if s in names}
        (args.output / "bac_oficial_2024_2026.json").write_text(
            json.dumps(named, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
