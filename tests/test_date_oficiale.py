# SPDX-License-Identifier: GPL-3.0-or-later
"""Official-data aggregates: generator logic on synthetic rows, published files on shape."""
import csv
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "date_istorice"


def module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = module(DATA / "generare_din_date_oficiale.py", "official_generator")
ranking = module(ROOT / "scripturi" / "ierarhie.py", "ranking_helpers")


def portal_row(code, siiir, spec, seats, taken, last, previous="-", bilingual="-"):
    return {"j": "B", "c": code, "l": "Liceul Demo " + siiir[-1], "lc": siiir, "m": "URBAN",
            "sp": spec, "lp": "Limba română", "lb": bilingual, "nlt": str(seats),
            "nlo": str(taken), "fi": "Zi", "p": "Real", "f": "Teoretică", "d": "NU",
            "um": last, "uma": previous}


class GeneratorTests(unittest.TestCase):
    def test_previous_year_is_joined_on_school_not_on_renumbered_code(self):
        y2025 = [portal_row("101", "4000000001", "Mate-Info", 28, 28, "9.10", "9.00"),
                 portal_row("102", "4000000002", "Mate-Info", 28, 28, "7.10", "7.00")]
        # 2026: codes swapped between schools, and the portal's own "uma" is wrong.
        y2026 = [portal_row("102", "4000000001", "Mate-Info", 28, 28, "8.90", "7.10"),
                 portal_row("101", "4000000002", "Mate-Info", 28, 20, "5.00", "9.10"),
                 portal_row("103", "4000000003", "Filologie", 28, 28, "6.00", "-")]
        result = gen.praguri(y2025, y2026)
        self.assertEqual(result["2026"]["102"]["ultima_medie_2025"], 9.10)
        self.assertEqual(result["2026"]["102"]["ultima_medie_2024"], 9.00)
        self.assertEqual(result["2026"]["102"]["cod_2025"], "101")
        self.assertEqual(result["2026"]["101"]["ultima_medie_2025"], 7.10)
        self.assertIsNone(result["2026"]["103"]["ultima_medie_2025"])
        self.assertEqual(result["2025"]["101"]["ultima_medie_2024"], 9.00)

    def test_ambiguous_previous_year_and_bad_values_are_rejected(self):
        twin = [portal_row("101", "4000000001", "Mate-Info", 28, 28, "9.1"),
                portal_row("102", "4000000001", "Mate-Info", 28, 28, "9.0")]
        result = gen.praguri(twin, [portal_row("201", "4000000001", "Mate-Info", 28, 28, "9.2")])
        self.assertIsNone(result["2026"]["201"]["ultima_medie_2025"])
        with self.assertRaisesRegex(ValueError, "range"):
            gen.praguri([portal_row("101", "4000000001", "X", 28, 28, "91")], [])
        with self.assertRaisesRegex(ValueError, "seat"):
            gen.praguri([portal_row("101", "4000000001", "X", 28, 60, "9")], [])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            gen.praguri([portal_row("101", "4000000001", "X", 28, 28, "9")] * 2, [])

    def test_ranking_counts_only_bucharest_and_ranges_ties(self):
        rows = [("4061100001", 9.5), ("4061100002", "9.5"), ("4061100003", 8),
                ("4061100004", ""), ("1061100005", 10)]
        result = gen.ierarhie(rows)
        self.assertEqual(result, {"candidati_cu_medie": 3, "fara_medie": 1,
                                  "distributie": [[9.5, 2, 1, 2], [8.0, 1, 3, 3]]})
        anchors = ranking.ancore_din_distributie(result["distributie"])
        self.assertEqual(anchors, [(2, 9.5), (3, 8.0)])
        with self.assertRaises(ValueError):
            ranking.ancore_din_distributie([[8.0, 1, 1, 1], [9.0, 1, 2, 2]])

    def test_bac_counts_current_cohort_and_suppresses_small_cells(self):
        rows = [{"siiir": "4061100001", "promotie": "2025-2026", "status": "Promovat", "medie": 8.0}] * 9
        rows += [{"siiir": "4061100001", "promotie": "2025-2026", "status": "Nepromovat", "medie": ""},
                 {"siiir": "4061100001", "promotie": "2025-2026", "status": "Absent", "medie": ""},
                 {"siiir": "4061100001", "promotie": "2024-2025", "status": "Nepromovat", "medie": ""},
                 {"siiir": "4061100002", "promotie": "2025-2026", "status": "Promovat", "medie": 9.0},
                 {"siiir": "1061100003", "promotie": "2025-2026", "status": "Promovat", "medie": 9.0}]
        result = gen.bac(rows, "2025-2026")
        self.assertEqual(set(result), {"4061100001"})
        self.assertEqual(result["4061100001"], {"prezenti": 10, "promovati": 9, "absenti": 1,
                                                "eliminati": 0, "rata_promovare_%": 90.0,
                                                "medie_promovati": 8.0})


class PublishedDataTests(unittest.TestCase):
    def test_official_thresholds(self):
        data = json.loads((DATA / "praguri_oficiale_2025_2026.json").read_text())
        self.assertEqual({y: len(v) for y, v in data.items()}, {"2025": 346, "2026": 424})
        for year, rows in data.items():
            for code, r in rows.items():
                self.assertRegex(code, r"^\d{3}$")
                self.assertRegex(r["siiir"], r"^40\d{8}$")
                self.assertTrue(r["locuri"] > 0 and 0 <= r["ocupate"] <= r["locuri"] + 5)
                for key in ("ultima_medie", "ultima_medie_2025", "ultima_medie_2024"):
                    if r.get(key) is not None:
                        self.assertTrue(0 <= r[key] <= 10, (year, code, key))
        y26 = data["2026"]
        self.assertEqual(sum(r["locuri"] for r in y26.values()), 17846)
        self.assertEqual(sum(r["ocupate"] for r in y26.values()), 14715)
        # Previous-year values must agree with the 2025 table they were joined from.
        for r in y26.values():
            if r["cod_2025"]:
                self.assertEqual(r["ultima_medie_2025"], data["2025"][r["cod_2025"]]["ultima_medie"])
        with open(DATA / "praguri_oficiale_2026.csv", newline="", encoding="utf-8") as f:
            table = list(csv.DictReader(f))
        self.assertEqual(len(table), 424)
        self.assertEqual({row["cod_2026"] for row in table}, set(y26))

    def test_full_ranking(self):
        data = json.loads((DATA / "ierarhie_completa_2024_2026.json").read_text())
        totals = {"2024": 16566, "2025": 17307, "2026": 15422}
        self.assertEqual({y: v["candidati_cu_medie"] for y, v in data.items()}, totals)
        for year, v in data.items():
            rank = 0
            previous = 11
            for average, count, first, last in v["distributie"]:
                self.assertTrue(0 <= average < previous and count > 0)
                self.assertEqual((first, last), (rank + 1, rank + count))
                rank, previous = last, average
            self.assertEqual(rank, totals[year])
        # The older page-index anchors must fall within (or a few places of) each block.
        anchors = json.loads((DATA / "ierarhie_ancore_2025_2026.json").read_text())
        for year in ("2025", "2026"):
            blocks = {a: (f, l) for a, _, f, l in data[year]["distributie"]}
            for pos, average in anchors[year]:
                first, last = blocks[average]
                self.assertTrue(first - 5 <= pos <= last + 5, (year, pos, average))

    def test_official_bac(self):
        data = json.loads((DATA / "bac_oficial_2024_2026.json").read_text())
        self.assertEqual(len(data), 99)
        for siiir, school in data.items():
            self.assertRegex(siiir, r"^40\d{8}$")
            self.assertTrue(school["liceu"])
            self.assertTrue(set(school["ani"]) <= {"2024", "2025", "2026"})
            for cell in school["ani"].values():
                self.assertGreaterEqual(cell["prezenti"], gen.MIN_BAC_CANDIDATES)
                self.assertTrue(0 <= cell["promovati"] <= cell["prezenti"])
                self.assertTrue(0 <= cell["rata_promovare_%"] <= 100)
                if cell["medie_promovati"] is not None:
                    self.assertTrue(6 <= cell["medie_promovati"] <= 10)


if __name__ == "__main__":
    unittest.main()
