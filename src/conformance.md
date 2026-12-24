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
Each notation family lists the identifiers of its vectors under “Conformance vectors”.
Authors MUST mark each normative input example in §6 with a fenced code block.
The opening line uses three backticks followed immediately by `normative`, a space, and the vector name.
The block contains the vector source including the last newline.
Other snippets illustrate syntax.
The `just validate` command checks each marked input against its vector and section independently of the catalogue list.
The runner contract appears in `conformance/RUNNER.md`.

### Levels

At level `must`, every comparable normative projection MUST match exactly.
At level `should`, projections SHOULD match.
Report and justify any mismatch as a warning.
Level `may` permits divergence.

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

The [corpus](https://github.com/34dipity/aozorabunko_text) survey on 2026-06-25 covered 17,889 files.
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
[ADR-0004](https://github.com/34dipity/aozora-notation-spec/blob/main/docs/adr/0004-compound-indent-and-rare-bouten.md) extends [ADR-0003](https://github.com/34dipity/aozora-notation-spec/blob/main/docs/adr/0003-canonical-serialization-forms.md) with the canonical spellings and order.
See `indent_compound_styled`.

### Forms preserved as generic annotations

Processors retain unsupported bare bouten and right-side annotation markers as generic annotations under §6.14.
The survey found no bare ranges for `鎖線`, `破線`, or `黒三角傍点`.
The forward forms remain normative under [ADR-0004](https://github.com/34dipity/aozora-notation-spec/blob/main/docs/adr/0004-compound-indent-and-rare-bouten.md).

Ruby already defaults to the right.
The survey found no `の右に…のルビ` or `の右に…の注記` directives.
The side annotation `「X」に「Y」の注記` does occur.

Section 6.13 requires table and column openers and closers to form containers.
Only the deferred subdirectives inside those regions remain generic annotations.
The model defines no cell or row delimiter, even where editors use `／`.
The survey found one `段間に罫` and no directives for `上段`, `下段`, or `段組み適用外`.
The `段組み` region has no defined subdivisions.

### Still deferred

The survey found no `ここから中央揃え` and 11 instances of `ここからページの左右中央` without matching closers.
The latter remain generic annotations.
Section 6.6 covers centering within an indent.

Margined alignment with `地寄せ` and compound directives with embedded commands remain deferred.
Examples include `［＃ここからN字下げ、「」は返り点］` and `［＃ここから字下げ、ここから数式］`.
An unknown clause preserves the entire directive and raises [`unrecognised-container-directive`](diagnostics.md#unrecognised-container-directive).

The left-ruby block form `［＃左にルビ付き］…［＃左に「X」のルビ付き終わり］` occurs about twice.
Its reading appears in the closer.
The forward form remains normative.

The unnumbered `ローマ数字、面-区-点` extension remains deferred.
A numbered gaiji with a valid address follows §6.4, including the official §6.3 example.

Most remaining generic annotations represent free text or absent targets in file legends.
For example, `（例）［＃「第一章」は中見出し］` has no preceding chapter title.
Section 7.5 resolves a title with ruby by omitting readings, as in `heading_ruby_hint`.

Each family that gains normative text also gains a vector and an [Annex E](annex/changelog.md) entry.
