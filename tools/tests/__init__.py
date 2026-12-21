# Copyright (c) 2026 aozora-notation-spec contributors
"""Check source projections against the normative examples."""

import io
import json
import re
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tools import linkcheck
from tools import validate_vectors as suite


class _Links(unittest.TestCase):
    """Check links under the source directory that mdBook publishes."""

    def test_relative_links_cannot_leave_the_book(self) -> None:
        with TemporaryDirectory() as directory:
            repo = Path(directory)
            source = repo / "src"
            source.mkdir()
            (repo / "decision.md").touch()
            (source / "chapter.md").write_text(
                "[Decision](../decision.md)",
                encoding="utf-8",
            )
            errors = io.StringIO()
            with (
                patch.object(linkcheck, "REPO", repo),
                patch.object(linkcheck, "SRC", source),
                redirect_stderr(errors),
            ):
                if linkcheck.main() != 1 or "../decision.md" not in errors.getvalue():
                    self.fail("Accepted a relative link to an unpublished file")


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

    def test_accented_ruby_survives_composition(self) -> None:
        left = "\N{LEFT TORTOISE SHELL BRACKET}"
        right = "\N{RIGHT TORTOISE SHELL BRACKET}"
        canonical = f"{left}Étude{right}《エチュード》\n"
        for form, source in [
            ("digraph", f"{left}E'tude{right}《エチュード》\n"),
            ("composed", canonical),
        ]:
            path = suite.VECTORS / f"ruby_accent_{form}" / "vector.json"
            if not path.is_file():
                self.fail(f"Missing accented ruby example: {form}")
            case = json.loads(path.read_text(encoding="utf-8"))
            expected = case["expected"]
            if case["source"] != source or expected["serialize"] != canonical:
                self.fail(f"Incorrect accent normalization: {form}")
            if expected["nodes"] != [{"kind": "ruby", "span": {"start": 0, "end": 33}}]:
                self.fail(f"Incomplete ruby span: {form}")
            if "<ruby>Étude<rp>" not in expected["html"]:
                self.fail(f"Incorrect rendered base: {form}")
            if bool(expected["diagnostics"]) != (source != canonical):
                self.fail(f"Unexpected accent diagnostic: {form}")

    def test_iteration_gaiji_obeys_the_ruby_marker(self) -> None:
        for form, start, end in [
            ("prefixed", 0, 69),
            ("prefixed_explicit", 3, 72),
            ("short", 0, 54),
            ("short_explicit", 3, 57),
        ]:
            path = suite.VECTORS / f"ruby_iteration_{form}" / "vector.json"
            if not path.is_file():
                self.fail(f"Missing iteration mark example: {form}")
            case = json.loads(path.read_text(encoding="utf-8"))
            expected = case["expected"]
            span = {"start": start, "end": end}
            if expected["nodes"] != [{"kind": "ruby", "span": span}]:
                self.fail(f"Incorrect iteration mark scope: {form}")
            lead = "<p>益<ruby>" if start else "<p><ruby>益"
            html = expected["html"]
            if not html.startswith(lead) or "U+303B" not in html:
                self.fail(f"Incorrect rendered iteration mark: {form}")
            saved = case["source"].replace("二の字点", "「二の字点」")
            if expected["serialize"] != saved:
                self.fail(f"Lost marker or address: {form}")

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

    def test_schema_rejects_missing_projections_and_section(self) -> None:
        schema = json.loads(suite.SCHEMA.read_text(encoding="utf-8"))
        validator = suite.jsonschema.Draft202012Validator(schema)
        path = suite.VECTORS / "plain_text" / "vector.json"
        case = json.loads(path.read_text(encoding="utf-8"))
        validator.validate(case)
        for key in ("nodes", "pairs", "diagnostics", "serialize", "html"):
            expected = case["expected"].copy()
            del expected[key]
            if validator.is_valid({**case, "expected": expected}):
                self.fail(f"Accepted missing expected.{key}")
        del case["meta"]["spec_section"]
        if validator.is_valid(case):
            self.fail("Accepted missing spec_section")
        case["meta"].update(level="may", spec_section="6")
        if validator.is_valid({**case, "expected": {}}):
            self.fail("Accepted an empty projection set")

    def test_normative_examples_have_vectors_and_sections(self) -> None:
        source = suite.REPO / "src"
        paths = list(source.rglob("*.md"))
        sections = set()
        cases = {
            path.parent.name: json.loads(path.read_text(encoding="utf-8"))["meta"][
                "spec_section"
            ]
            for path in suite.VECTORS.glob("*/vector.json")
        }
        for path in paths:
            text = path.read_text(encoding="utf-8")
            sections.update(re.findall(r"^#+ (\d+(?:\.\d+)*)\.? ", text, re.MULTILINE))
            heading = re.match(r"# (6\.\d+) ", text)
            if heading:
                examples = text.partition("## Conformance vectors")[2]
                names = {
                    name.replace("-", "_")
                    for name in re.findall(r"`([a-z][a-z0-9_-]*)`", examples)
                }
                if not names or not names.issubset(cases):
                    self.fail(f"{path}: missing vectors {names - cases.keys()}")
                if heading[1] not in {cases[name] for name in names}:
                    self.fail(f"No example tests section {heading[1]}")
        if not cases or not sections or set(cases.values()) - sections:
            self.fail(f"Unmapped sections: {set(cases.values()) - sections}")

    def test_html_alone_cannot_establish_conformance(self) -> None:
        schema = json.loads(suite.SCHEMA.read_text(encoding="utf-8"))
        validator = suite.jsonschema.Draft202012Validator(schema)
        path = suite.VECTORS / "plain_text" / "vector.json"
        case = json.loads(path.read_text(encoding="utf-8"))
        case["meta"]["level"] = "may"
        case["expected"] = {"html": case["expected"]["html"]}
        if validator.is_valid(case):
            self.fail("Accepted a vector with no normative comparison")
        case["expected"]["pairs"] = []
        validator.validate(case)

    def test_normative_source_blocks_match_the_governing_vectors(self) -> None:
        examples = set()
        for page in (suite.REPO / "src").rglob("*.md"):
            text = page.read_text(encoding="utf-8")
            for block in text.split("```normative")[1:]:
                header, _, body = block.partition("\n")
                name = header.strip()
                if not re.fullmatch(r"[a-z0-9_]+", name):
                    self.fail(f"{page}: invalid normative example {header}")
                path = suite.VECTORS / name / "vector.json"
                if not path.is_file():
                    self.fail(f"{page}: missing normative vector {name}")
                vector = json.loads(path.read_text(encoding="utf-8"))
                section = vector["meta"]["spec_section"]
                if not text.startswith(f"# {section} "):
                    self.fail(f"{page}: {name} belongs to section {section}")
                source, fence, _ = body.partition("```")
                if not fence or source != vector["source"]:
                    self.fail(f"{page}: wrong source for {name}")
                examples.add(name)
        if "tate_chu_yoko_repeated_opener" not in examples:
            self.fail("The competing opener example needs a normative vector")
