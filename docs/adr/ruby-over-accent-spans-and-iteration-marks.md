---
date: 2026-12-21
---

# Ruby over accent spans and iteration marks

## Status

Proposed for §§6.1 and 6.4.
The decision narrows [ADR-0002](0002-implicit-ruby-base-extent.md) and [ADR-0003](0003-canonical-serialization-forms.md).

## Context

The [guide](https://www.aozora.gr.jp/annotation/etc.html#ruby) assigns a reading to an accented word without a marker.
The [manual](https://www.aozora.gr.jp/aozora-manual/index-input.html#ruby) counts a gaiji for `U+303B` as kanji.
The [corpus](https://github.com/P4suta/aozorabunko_text/tree/2829114397cedb8de96d5c0b5bd8f5279075cda2/%E4%BD%9C%E5%93%81) includes accented ruby in `森鴎外/蛇.txt` and the short address in `小野梓/祝東京専門学校之開校.txt`.

## Decision

Treat one accented Latin word in an accent span as a complete base after composition.
Serializers may keep the marker on an accent span for compatibility with marked text.
Count a gaiji resolving to `U+303B` as kanji for parsing and marker omission.
Keep the source delimiters and address when saving.

## Alternatives

Relying on a decomposition diagnostic loses the base after saving.
Extending the character class to literal `U+303B` would go beyond the manual.

## Consequences

Processors need the resolved character and the original notation.
Ordinary bracketed prose and mixed phrases remain outside the accent rule.
Revisit the boundary if the guide gives a phrase one implicit reading.

## Confirmation

Section 6.1 checks both spellings of the accented word and both address forms with and without an explicit marker.
