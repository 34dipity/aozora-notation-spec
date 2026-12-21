---
date: 2026-12-21
---

# Keep paired tate-chu-yoko around gaiji

## Status

Proposed for §§6.3 and 7.6.
The decision narrows the forward form in [ADR-0003](0003-canonical-serialization-forms.md).

## Context

The [official guide](https://www.aozora.gr.jp/annotation/etc.html#tatechu_yoko) uses paired markers when a quoted target containing gaiji fails.
The guide leaves recovery unspecified.
In the [corpus](https://github.com/P4suta/aozorabunko_text/tree/2829114397cedb8de96d5c0b5bd8f5279075cda2/%E4%BD%9C%E5%93%81), 31 of 165 nonempty same-line ranges contain `※［＃`.
The count uses nonoverlapping matches through the first closer.
For example, [an essay on science](https://github.com/P4suta/aozorabunko_text/blob/2829114397cedb8de96d5c0b5bd8f5279075cda2/%E4%BD%9C%E5%93%81/%E4%B8%AD%E8%B0%B7%E5%AE%87%E5%90%89%E9%83%8E/%E7%A5%9E%E4%BB%99%E9%81%93%E3%81%A8%E7%A7%91%E5%AD%A6.txt) combines a digit with a fractional gaiji.

## Decision

Pair each closer with the nearest pending opener within the same line and block.
Require a direct gaiji to preserve nested constructs.
Apply the usual canonical rules inside the range.
Keep unpaired markers as generic directives.

## Alternatives

Converting every range to a forward reference would discard the distinction the guide explicitly makes.
Recognizing all pairs would also change how processors render other content, including subscripts in [a study of ageing](https://github.com/P4suta/aozorabunko_text/blob/2829114397cedb8de96d5c0b5bd8f5279075cda2/%E4%BD%9C%E5%93%81/%E4%B8%AD%E8%B0%B7%E5%AE%87%E5%90%89%E9%83%8E/%E8%80%81%E9%BD%A2%E5%AD%A6.txt).

## Consequences

Processors need to inspect the enclosed content before combining it.
Revisit the restriction if the guide extends paired notation or a separate decision defines the remaining corpus forms.

## Confirmation

The §6.3 vectors check the official example and recovery boundaries.
Two competing openers yield a generic marker followed by one `combineUpright` node.
