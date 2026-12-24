# 6.4 Gaiji (外字)

## Synopsis

A *gaiji* (外字, "external character") is a glyph outside the assumed character repertoire — a rare kanji, a special kana, a symbol.
It is written as a `※［＃…］` reference carrying a human description and, where possible, a machine address (a JIS X 0213 men-ku-ten or a Unicode code point) that resolves it to an actual character.

## Notation

```abnf
gaiji-ref = REFMARK directive          ; ※［＃ description 〔、address〕 ］
```

```text
※［＃「てへん＋劣」、第3水準1-84-77］     ← JIS X 0213 men-ku-ten
※［＃「口＋世」、U+546D、123-4］          ← Unicode reference (+ provenance)
※［＃「土へん＋竒」、123-4］              ← description only (provenance locator)
※［＃二の字点、1-2-22］                  ← named, with men-ku-ten
※［＃二重かっこ開く］                    ← named, dictionary-resolved (no address)
```

A description in `「…」` quotes stands on its own.
A processor recognizes a **bare description with no address** only when it names a known dictionary entry.
For example, `※［＃二重かっこ開く］` resolves to `｟`, the same character as the upstream `始め二重括弧` entry.
Canonical serialization quotes the description as `※［＃「二重かっこ開く」］` (`gaiji_double_paren`).

A bare **`ローマ数字N`** description such as `※［＃ローマ数字17］` also qualifies.
The processor composes the numeral from the single-letter Roman numerals starting at U+2160 (uppercase) or U+2170 (lowercase, `ローマ数字N小文字`).
For example, `17` yields `ⅩⅤⅠⅠ` (`Ⅹ` + `Ⅴ` + `Ⅰ` + `Ⅰ`).
Values of 13 and above have no single JIS X 0213 cell, so the corpus pairs them with a page-line locator.
Canonical serialization yields `※［＃「ローマ数字17」］` (`roman_numeral`).

Related forms include `〔…〕` (§4.3, [Annex A](../annex/accent-table.md)) and the iteration marks `／＼` and `／″＼` ([Annex B](../annex/gaiji.md)).

### Standalone form (tolerant)

Some 凡例 use `［＃description〔、address〕］` without a leading `※` as a standalone descriptive note.
Processors SHOULD recognize a `gaiji` node when the body carries a resolvable description, men-ku-ten, or page-line address and serialize it without a `※`.
The corpus attests this extension (`standalone_gaiji`).
The reference-mark form remains canonical in `external_character.html`.

## Parameters

- The **description** before the first `、` can be a radical composition (`木＋世`), a name (`二の字点`), or a single character.
- The optional **address** after `、` can include any combination of a JIS X 0213 men-ku-ten (`第N水準P-R-C`, `面区点番号P-R-C`, or `P-R-C`), a `U+XXXX` code point, and a page-line locator.

## Semantics

- The `gaiji` node spans the whole `※［＃…］` reference.
  [Annex B](../annex/gaiji.md) requires resolution in order of explicit Unicode value, men-ku-ten, Roman numeral composition, named description, then single-character description.
- On success the node carries the resolved character or character sequence, including combining sequences and composed numerals such as `ⅩⅤⅠⅠ`.
  The reference renderer (§8) emits the full result with optional styling.
  The [ruby base rule](https://github.com/34dipity/aozora-notation-spec/blob/main/docs/adr/ruby-over-accent-spans-and-iteration-marks.md) applies to a gaiji resolving to `U+303B` (§6.1).
- Canonical serialization quotes the description and retains the address, including any prefix and page-line locator.
  The serializer keeps the gaiji reference even after resolution.
  Recovery serialization preserves the decoded input (§7.6).

## Error conditions

An **unresolved** reference raises [`unresolved-gaiji`](../diagnostics.md#unresolved-gaiji) (warning) and falls back to the description text.

## Conformance vectors

`gaiji`, `gaiji_double_paren`, `roman_numeral`, `unresolved-gaiji`,
`accent-decomposition-applied`.
