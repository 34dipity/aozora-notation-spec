# Annex B. Gaiji resolution

This annex defines how a `※［＃…］` gaiji reference (§6.4) resolves to one or more characters.
The resolution order and recognized forms are **normative**.
The underlying JIS X 0213 and description tables are versioned data (§11.5).

## B.1 Reference forms

A gaiji reference is `※` followed by a directive whose body is a glyph **description** optionally followed by an address.

| Form | Example | Address |
|---|---|---|
| Men-ku-ten (JIS X 0213) | `※［＃「てへん＋劣」、第3水準1-84-77］` | `第N水準 面-区-点` |
| Unicode reference | `※［＃「口＋世」、U+546D、123-4］` | `U+XXXX` (+ page-line) |
| Description only | `※［＃「土へん＋竒」、123-4］` | page-line locator only |
| Named (JIS X 0213) | `※［＃二の字点、1-2-22］` | `面-区-点` |
| Named with prefix (JIS X 0213) | `※［＃二の字点、面区点番号1-2-22］` | `面区点番号面-区-点` |

The body before the first `、` is the human description (a radical composition like `木＋世`, or a name like `二の字点`).
The `、`-separated trailer carries the addresses.
A bare page-line locator (`123-4`) records provenance and cannot resolve a character.

## B.2 Resolution order

A processor tries each form in order and stops at the first match.

1. An explicit `U+XXXX` in the body resolves only if it names a Unicode scalar (`char::from_u32` semantics).
2. A JIS X 0213 **men-ku-ten** (`第N水準P-R-C`, `面区点番号P-R-C`, or `P-R-C`) resolves to the scalar or combining sequence for that cell.
3. A **Roman numeral description** (`ローマ数字N` or `ローマ数字N小文字`) resolves by composition under §6.4.
   For example, `ローマ数字17` yields `ⅩⅤⅠⅠ` without a table lookup.
4. A **description** that names a known glyph resolves through the description table (外字注記辞書).
5. A **single-character description** resolves to that character.

If none resolves, the processor reports [`unresolved-gaiji`](../diagnostics.md#unresolved-gaiji) (warning) and the reference falls back to its description text (§6.4, §8).

## B.3 Special forms

- **くの字点** (kunojiten, the vertical iteration mark) uses `／＼` and its voiced form uses `／″＼`.
  Both are independent of the `※［＃…］` notation.
- A men-ku-ten cell MAY map to a **combining sequence**, such as a base kana plus a combining mark.
  Resolution yields the full sequence.

## B.4 Round-trip

Resolution determines the text for rendering and the ruby base rule in §6.1.
Canonical serialization preserves the reference and any address prefix and quotes the description (§6.4).
Recovery serialization preserves the decoded input (§7.6).

> The men-ku-ten and description tables derive from JIS X 0213 ([§12 \[JISX0213\]](../references.md)) and Aozora Bunko's 外字注記辞書.
> A processor SHOULD treat them as trusted, versioned inputs (§11.5).
