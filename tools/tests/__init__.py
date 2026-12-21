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
