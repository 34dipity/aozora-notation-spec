# Change log

The specification follows [Keep a Changelog](https://keepachangelog.com/) and [Semantic Versioning](https://semver.org).
Before 1.0, normative changes that can break a conforming processor increase the minor version.
Backward-compatible additions and fixes increase the patch version.
From 1.0.0 onward, breaking changes increase the major version.

## [Unreleased]

### Added

- The initial framework covers the introduction, RFC 2119 conventions, document model and encoding, normalization, ABNF, and structural processing model.
  It also covers reference rendering, diagnostics, conformance, security, references, and annexes.
- Ruby includes left-side ruby, which combines with okurigana and a return mark to form a saidoku-moji (再読文字).
  Bouten and bousen include the range form, the 左に position, and the rare 鎖線, 破線, and 黒三角傍点 variants.
- The catalogue includes tate-chu-yoko and gaiji with men-ku-ten, U+XXXX, description fallback, and `〔…〕` accent decomposition.
- Layout covers block and single-line 字下げ, 地付き, and 地上げ, including the 折り返し字下げ hanging form.
  It also covers the 字詰め block width and single-line centering with ページの左右中央 or 中央揃え.
  Tables and columns (表 and N段組) form block containers.
- The catalogue includes keigakomi, warichu, breaks, and illustrations.
  Headings combine 大, 中, or 小 levels with standard, 同行, or 窓 styles.
  Forward references promote headings to `<h1>` through `<h3>`.
  Paired and block forms also apply.
- Bold and italic (太字 and 斜体) support forward references, bare inline ranges, and ここから block ranges.
  Other families include input-editor annotations and double-angle quotation (二重山括弧), which displays `≪…≫` as `《…》`.
- Provisional forms include block centering, margined right alignment (地寄せ), and table and column subdirectives (上段, 下段, and 段間に罫).
- The conformance suite includes vectors in `conformance/vectors/`, a JSON Schema, and a runner contract.
- Decision records in `docs/adr/` address gaps and ambiguities in the official 注記一覧.

### Changed

- Count `ヶ` and `〇` as kanji when inferring a ruby base or omitting its marker (§6.1).
  Continue to treat `ヵ` as katakana.
- Attach ruby to an accented Latin word in `〔…〕` and count a gaiji resolving to `U+303B` as kanji (§6.1).
  Recognize the `面区点番号` prefix on a gaiji address and retain it in serialization (§6.4).
- Keep paired tate-chu-yoko around same-line gaiji (§6.3).
  Use the existing `combineUpright` node and `aozora-combine-upright` class in place of the draft names `tate-chu-yoko` and `aozora-tcy`.
- Supply `meta.spec_section` for each vector and all five projections for every `must` vector (§10.3).
  Use empty arrays for absent nodes and pairs.
  Reference HTML remains informative.
- Section 6.15 corrects the earlier interpretation of `《《…》》` as double-bracket bouten under the leftmost-longest rule.
  The input `≪…≫` (U+226A and U+226B) displays as `《…》` (U+300A and U+300B).
  Literal `《《…》》` in source has two ruby openers and raises `nested-ruby`.
  The `angle_quote` vector replaces `double_ruby`.
