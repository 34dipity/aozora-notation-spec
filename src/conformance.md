# 10. Conformance

## 10.1 Conforming processor

A conforming processor produces a result for every input under §2.4.
It applies the normalization in §4 and the model in §§5–7.
It satisfies each normative `must` expectation in §10.3.
Rendering and serialization are optional capabilities.
A processor MUST NOT contradict a normative expectation in a `must` vector.

## 10.2 The role of this specification (master)

Every normative example in §6 corresponds to a vector.
Processors SHOULD pin a release or revision and run the suite in continuous integration.

## 10.3 Conformance suite

Each `vector.json` in `conformance/vectors/` follows `conformance/schema/vector.schema.json`.
The field `meta.spec_section` names the governing section.
Each notation family lists the identifiers of its normative examples under “Conformance vectors”.
The `just validate` command checks the references and section numbers.
The runner contract appears in `conformance/RUNNER.md`.

### Levels

| Level | Obligation |
|---|---|
| **must** | Every comparable normative projection MUST match exactly. |
| **should** | Projections SHOULD match; a documented mismatch is a warning, not non-conformance. |
| **may** | Informational; divergence is permitted. |

The suite provides all five projections for every `must` vector.
Runners MUST compare `nodes`, `pairs`, and `diagnostics` for every `must` vector, including empty arrays.
Runners MUST compare `serialize` when the processor has a serializer.
The `html` projection remains informative under §8.
A stricter rendering check MAY fail a product test independently of conformance.
Missing required fields, internal processor errors, and cases without a comparable normative projection invalidate the run.

## 10.4 Claiming conformance

An implementation claiming conformance SHOULD name its target revision, projections, and results.
It SHOULD justify divergences for `should` and `may` cases.

## 10.5 Coverage and growth

The [corpus](https://github.com/P4suta/aozorabunko_text) survey on 2026-06-25 covered 17,889 files.
The counts below refer to occurrences in that survey.
The reference implementation classified 2,848 annotations as unknown after issue #78, down from 3,418.

### Recognized forms awaiting full coverage

Processors MAY retain the following forms as generic annotations under §6.14 until the catalogue defines their full semantics.
The reference implementation recognizes them separately.

File legends use `［＃］` for editor notes, `［＃…］` for return marks, and `［＃（…）］` for reading aids.
The survey found about 14,000 instances of the first form.

Bare ranges include font sizes such as `［＃{N}段階…文字］…［＃…文字終わり］` and horizontal text such as `［＃横組み］…終わり`.
The survey found about 15,000 font ranges and 3,000 horizontal ranges.
It also found about 8,000 `［＃行右/左小書き］…終わり` ranges and 2,500 `［＃キャプション］…終わり` ranges.

Block forms of `罫囲み` and `割り注` begin with `ここから`.
Their bare forms remain inline.
Other layout forms include `天から{N}字下げ` and `改行天付き、折り返して{N}字下げ`.
Range bouten marks the run from X to Y with `「X」～「Y」に<kind>` or the variant separator `〜`.

Editor notes include `「X」はママ`, `「X」は底本では「Y」`, and `「X」に「Y」の注記`.
Numbered illustrations use `［＃挿絵{N}（…）入る］`.
A caption can precede a figure in `「caption」のキャプション付きの(図|挿絵|写真)（file）入る`.

### Normative examples from issue #78

Section 6.19 defines `［＃本文終わり］` as a block leaf and `［＃改行］` as an inline leaf.
The survey found 242 and 165 occurrences respectively.
The corresponding vectors are `body_end` and `forced_break`.

Section 6.6 accepts modifiers after `ここからN字下げ、` in any order.
They include `ゴシック体`, `横書き` or `横組み`, `罫囲み`, and `小さい活字`.
The same form supports centering within an indent with `ページの左右中央に`.
[ADR-0004](../docs/adr/0004-compound-indent-and-rare-bouten.md) extends [ADR-0003](../docs/adr/0003-canonical-serialization-forms.md) with the canonical spellings and order.
See `indent_compound_styled`.

### Closed as a boundary (kept lossless-generic)

These forms were reviewed in the #78 burn-down and **closed** for want of corpus
demand: a conforming processor retains the whole `［＃…］` as a generic annotation
(§6.14), round-tripping byte-exact. The measured occurrence is recorded so the
boundary is auditable.

- **Rare bouten in bare-range form** — `［＃鎖線］…［＃鎖線終わり］` and the
  破線 / 黒三角傍点 variants: **0 occurrences**. The forward-reference form
  (`「X」に鎖線の傍点` etc.) stays normative; the bare-range deferral is recorded
  in [ADR-0004](../docs/adr/0004-compound-indent-and-rare-bouten.md).
- **Right-side ruby / annotation** — the right side is already the default
  `｜《》` ruby, so an explicit `の右に…のルビ` bracket is redundant. The
  `の右に…のルビ` and `の右に…の注記` forms have **0 occurrences** (an earlier
  "≈8" was wrong); the attested side-annotation form `「X」に「Y」の注記` is
  recognised (above).
- **Table cell / row structure** — `［＃ここから表］` marks a *region*; there is
  no sanctioned cell or row delimiter (the full-width `／` is an editor
  convention). `段間に罫` appears just **once** across the sweep and `上段`/`下段`
  never appear as directives (**0**) — far too sparse to pin a sub-region model.
- **Column sub-regions** — `上段`/`下段`/`段組み適用外` as in-region directives:
  **0 occurrences**. The `段組み` region itself is recognised; it carries no
  sanctioned sub-region split.

### Still deferred

- **Block centring with no closer** — `ここから中央揃え` (**0**) and the attested
  `ここからページの左右中央` (**11**) appear in the corpus **without a matching
  closer**, so they do not fit the paired-container model and remain generic
  annotations. (Page-centring *within* an indent **is** supported — §6.6, above.)
- **地寄せ** (margined right-align) and **embedded-directive compounds** —
  `［＃ここからN字下げ、「」は返り点］`, `［＃ここから字下げ、ここから数式］` and the
  like: any unrecognised clause triggers the **decline-whole** rule, so the whole
  directive is retained losslessly and reports
  [`unrecognised-container-directive`](diagnostics.md#unrecognised-container-directive).
- **Left-ruby block form** (`［＃左にルビ付き］…［＃左に「X」のルビ付き終わり］`) —
  the paired-block counterpart of the forward-reference left-side ruby (which
  **is** normative). ~2 occurrences, and the reading sits in the *closer*, so it
  does not fit the streaming per-run container machinery. Pinned only on demand.
- The unnumbered `ローマ数字、面-区-点` extension remains deferred.
  A numbered gaiji with a valid address follows §6.4, including the official §6.3 example.

The full sweep leaves a residue of generic-annotation occurrences (down from
~194k before successive rounds of corpus grounding). The remainder is
overwhelmingly **correct** as a generic annotation: open-ended 入力者注 free-text
prose (not a fixed notation) and forward references whose target is genuinely
absent — legend *examples* like `（例）［＃「第一章」は中見出し］`, where the quoted
target never occurs as a preceding run. (A heading whose title merely carries
ruby is **not** such a case: its target is present, only ruby-split, and is
resolved ruby-stripped per §7.5 — see `heading_ruby_hint`.)

As a family in the first group gains full normative text it gains a vector,
recorded in [Annex E](annex/changelog.md). Coverage is tracked openly with
full-corpus evidence rather than implied — a processor is never asked to match
a behaviour this document has not pinned with a vector.
