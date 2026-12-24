# 6.3 Tate-chu-yoko (縦中横)

## Synopsis

Tate-chu-yoko sets a short run horizontally within a vertical line.
For example, a two-digit number reads as a unit.

## Notation

The [official guide](https://www.aozora.gr.jp/annotation/etc.html#tatechu_yoko) gives both a forward reference and a paired form for gaiji.

```abnf
tcy = LBRACK HASH LQUOTE target RQUOTE %s"は縦中横" RBRACK
tcy-open = LBRACK HASH %x7E26.4E2D.6A2A RBRACK
tcy-close = LBRACK HASH %x7E26.4E2D.6A2A.7D42.308F.308A RBRACK
```

```normative tate_chu_yoko_gaiji
［＃縦中横］（※［＃ローマ数字1、1-13-21］）［＃縦中横終わり］
```

## Parameters

The forward reference quotes a target in preceding text under §7.5.
The paired form encloses the target between two markers on the same line.
The target MUST include a `gaiji-ref` (§5.4) as a direct child of the range.
A gaiji nested inside another construct does not satisfy the requirement.
The range MUST stay within a single block (§7.3).
The [corpus](https://github.com/34dipity/aozorabunko_text/tree/2829114397cedb8de96d5c0b5bd8f5279075cda2) also contains pairs around fractions and subscripts.
The [pairing decision](https://github.com/34dipity/aozora-notation-spec/blob/main/docs/adr/paired-tate-chu-yoko-with-gaiji.md) limits recognition to ranges with gaiji.

## Semantics

Both forms yield `combineUpright`.
The paired form MUST cover the entire range, including both markers.
Its flat `nodes` projection contains one node for the range.
The `pairs` projection retains the delimiters of both markers and the enclosed gaiji.
Resolve the gaiji under §6.4 and render the whole target inside `<span class="aozora-combine-upright">` under §8.

Serialization MUST keep both markers and apply canonical serialization to their content under §7.6.
The forward form preserves the reference and its target.

## Error conditions

A missing forward target raises [`tcy-target-not-found`](../diagnostics.md#tcy-target-not-found) and leaves a generic annotation.
If a marker lacks a matching partner on the same line, the range crosses a block boundary, or the target lacks a direct gaiji, processors MUST preserve the markers as generic annotations under §6.14.
Process the intervening content normally.

Read the markers from left to right on each line.
Only the most recent opener since the previous closer can pair with the next closer.
An intervening opener replaces the pending opener and leaves the earlier marker as a generic annotation.
Each closer or block boundary clears the pending opener, even when the enclosed text lacks a direct gaiji.

```normative tate_chu_yoko_repeated_opener
［＃縦中横］［＃縦中横］※［＃「ローマ数字1」、1-13-21］［＃縦中横終わり］
```

## Conformance vectors

The forward cases are `tate_chu_yoko` and `tate_chu_yoko_found`.
The official paired example is `tate_chu_yoko_gaiji`.
The competing opener example is `tate_chu_yoko_repeated_opener`.
See `tate_chu_yoko_plain`, `tate_chu_yoko_unclosed`, and `tate_chu_yoko_split` for recovery.
