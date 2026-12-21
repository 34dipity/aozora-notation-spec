# Copyright (c) 2026 aozora-notation-spec contributors
"""Check source projections against the normative examples."""

import json
import unittest

from tools import validate_vectors as suite


class _Vectors(unittest.TestCase):
    """Exercise the same vectors that processors consume."""

    def test_empty_projections_identify_their_governing_section(self) -> None:
        sections = {"plain_text": "6", "pua_collision": "4", "unclosed_bracket": "9"}
        for case, section in sections.items():
            path = suite.VECTORS / case / "vector.json"
            vector = json.loads(path.read_text(encoding="utf-8"))
            if vector["meta"]["spec_section"] != section:
                self.fail(f"{case}: expected section {section}")
            expected = vector["expected"]
            for field in ("nodes", "pairs"):
                if expected.get(field) != []:
                    self.fail(f"{case}: missing or nonempty expected.{field}")

    def test_ruby_bases_cross_only_the_official_kanji_exceptions(self) -> None:
        cases = {
            "市ヶ谷《いちがや》": (0, 27),
            "二〇歳《はたち》": (0, 24),
            "数ヶ所《かしょ》": (0, 24),
            "数\N{FULLWIDTH VERTICAL LINE}ヶ所《かしょ》": (3, 27),
            "数ヵ所《かしょ》": (6, 24),
        }
        for path in suite.VECTORS.glob("ruby_*/vector.json"):
            vector = json.loads(path.read_text(encoding="utf-8"))
            source = vector["source"].rstrip("\n")
            if source not in cases:
                continue
            start, end = cases.pop(source)
            span = {"start": start, "end": end}
            if vector["expected"]["nodes"] != [{"kind": "ruby", "span": span}]:
                self.fail(f"Incorrect base in {source}")
            if vector["expected"]["serialize"] != vector["source"]:
                self.fail(f"Changed ruby boundary in {source}")
        if cases:
            self.fail(f"Missing ruby examples: {list(cases)}")

    def test_same_line_gaiji_ranges_project_one_nonoverlapping_node(self) -> None:
        cases = {
            "gaiji": ["combineUpright"],
            "plain": ["directive", "directive"],
            "unclosed": ["directive", "gaiji"],
            "split": ["directive", "gaiji", "directive"],
        }
        for form, kinds in cases.items():
            path = suite.VECTORS / f"tate_chu_yoko_{form}" / "vector.json"
            if not path.is_file():
                self.fail(f"Missing tate-chu-yoko example: {form}")
            vector = json.loads(path.read_text(encoding="utf-8"))
            expected = vector["expected"]
            if [node["kind"] for node in expected["nodes"]] != kinds:
                self.fail(f"Incorrect node kinds for {form}")
            openings = [pair["open"]["start"] for pair in expected["pairs"]]
            if form == "gaiji" and openings != [0, 24, 62]:
                self.fail("The inner gaiji delimiter pair must remain visible")
            if form != "gaiji" and expected["serialize"] != vector["source"]:
                self.fail(f"Lossy recovery for {form}")
