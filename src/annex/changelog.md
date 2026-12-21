# Annex E. Change log

This annex summarizes the authoritative `CHANGELOG.md` at the repository root.

## Draft v0.1.0 (unreleased) <!-- x-release-please-version -->

**Added**

The draft includes the initial framework (§§1–5, 7–12) and annexes.

- Ruby includes left-side ruby for saidoku-moji and the left-side annotation 注記.
  Bouten and bousen include ranges, the 左に position, and the rare 鎖線, 破線, and 黒三角傍点 variants.
- The catalogue covers tate-chu-yoko, gaiji, keigakomi, warichu, and breaks.
  Layout containers include the 折り返し字下げ hanging form, 字詰め line width, the single-line centering marker, combined 字下げ and ページ左右中央, tables (表), and columns (段組).
- Headings combine 大, 中, or 小 levels with standard, 同行, or 窓 styles in forward-reference, paired, and block forms.
  Other families include illustrations, the bundled caption `挿絵（file）「caption」入る` (§6.11), bold and italic (太字 and 斜体), input-editor annotations, and double-angle quotation (二重山括弧, `≪…≫` displayed as `《…》`).
- Section 6.16 covers superscripts, subscripts, and side glyphs (上付き小文字, 下付き小文字, 行右小書き, and 行左小書き).
  Section 6.17 covers character size (`N段階大きな/小さな文字`) in forward references and `ここから/ここで` blocks.
  Section 6.18 covers horizontal writing (横組み) with `は横組み` inline and `ここから/ここで` blocks.
- Provisional forms include block centering, 段組 subdirectives, the left-ruby block, and the standalone caption directive (§10.5).
- The conformance suite includes a schema, vectors, and a runner contract.
  Decision records appear in `docs/adr/`.

**Changed**

Ruby treats `ヶ` and `〇` as kanji and `ヵ` as katakana (§6.1).
An accented Latin word in `〔…〕` can carry ruby, and a gaiji resolving to `U+303B` counts as kanji.
Gaiji addresses retain the optional `面区点番号` prefix (§6.4).
Paired tate-chu-yoko around same-line gaiji uses `combineUpright` and the reference class `aozora-combine-upright` (§6.3).
The draft called the node `tate-chu-yoko` and the class `aozora-tcy`.
Every vector needs `meta.spec_section`, and every `must` vector needs all five projections (§10.3).
Use empty arrays for absent nodes and pairs.
Reference HTML remains informative.

Section 6.15 corrects the earlier interpretation of `《《…》》` as double-bracket bouten under the leftmost-longest rule.
The input `≪…≫` (U+226A and U+226B) displays as `《…》` (U+300A and U+300B).
Literal `《《…》》` in source has two ruby openers and raises `nested-ruby`.
The `angle_quote` vector replaces `double_ruby`.

The specification follows [Semantic Versioning](https://semver.org).
Before 1.0, normative changes that can break a conforming processor increase the minor version.
Backward-compatible additions and fixes increase the patch version.
Section 10.5 explains how provisional families gain `must` coverage.
