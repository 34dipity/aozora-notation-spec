# 6.1 Ruby (ルビ)

## Synopsis

Ruby attaches a small **reading** (furigana) to a **base** run of text.
It is the most common construct in the corpus.

## Notation

```abnf
ruby = [ BAR base ] RUBY-OPEN reading RUBY-CLOSE
ruby-kanji-exception = %x4EDD / %x3005 / %x3006 / %x3007 / %x30F6
```

The reading follows the base in double angle brackets.
The fullwidth vertical line `｜` (U+FF5C) marks an explicit base.

## Parameters

The explicit base starts immediately after `｜` and ends immediately before `《`.
Without the marker, a processor MUST take the maximal trailing run of kanji in the preceding text.
It MAY also take a single run of hiragana, katakana, or Latin letters.
An implicit base MUST stop at a change of class or at a preceding notation construct.

For both parsing and marker omission, processors MUST count `仝々〆〇ヶ` as kanji.
The [official ruby rules](https://www.aozora.gr.jp/annotation/etc.html#ruby) and the [input manual](https://www.aozora.gr.jp/aozora-manual/index-input.html#ruby) give the five exceptions.
The class excludes `ヵ` (U+30F5), which remains katakana.
The [corpus](https://github.com/P4suta/aozorabunko_text/tree/2829114397cedb8de96d5c0b5bd8f5279075cda2/%E4%BD%9C%E5%93%81) contains the following examples.
Each reading covers all three characters.

```normative ruby_ichigaya
市ヶ谷《いちがや》
```

```normative ruby_ideographic_zero
二〇歳《はたち》
```

The boundary examples use the same reading to isolate the effect of the marker.
The implicit base includes `数`.

```normative ruby_implicit_small_ke
数ヶ所《かしょ》
```

The explicit marker excludes `数` and MUST survive serialization (§7.6).

```normative ruby_explicit_small_ke
数｜ヶ所《かしょ》
```

After `ヵ`, only `所` receives the reading.

```normative ruby_small_ka_boundary
数ヵ所《かしょ》
```

The reading between `《` and `》` MUST NOT contain another ruby.

## Semantics

The `ruby` node carries the base and reading.
Its span begins at the marker or the first implicit base character and includes the closing `》`.
The reference renderer uses HTML `<ruby>` with `<rp>` fallback parentheses (§8).

Canonical serialization omits `｜` exactly when the implicit form preserves the base ([ADR-0003](https://github.com/P4suta/aozora-notation-spec/blob/main/docs/adr/0003-canonical-serialization-forms.md)).
Recovery serialization preserves the decoded input, including an explicit `｜` (§7.6).

## Error conditions

An empty reading after an explicit base raises [`empty-ruby-reading`](../diagnostics.md#empty-ruby-reading) and leaves plain text.
A bare `《》` is literal text and raises no error.

An opening `《` within a reading raises [`nested-ruby`](../diagnostics.md#nested-ruby) at the inner opener.
The processor recovers the outer ruby where possible.
Adjacent `《《` also opens two readings.
Double-angle quotations use `≪…≫` (§6.15).

A missing `》` raises [`unclosed-bracket`](../diagnostics.md#unclosed-bracket) and leaves plain text.

## Conformance vectors

The corpus cases are `ruby_ichigaya` and `ruby_ideographic_zero`.
The boundary cases are `ruby_implicit_small_ke`, `ruby_explicit_small_ke` and `ruby_small_ka_boundary`.
See also `ruby_explicit`, `ruby_implicit` and `mixed_ruby_bouten`.
The recovery cases include `empty_ruby_reading`, `nested_ruby` and `unclosed_bracket`.
