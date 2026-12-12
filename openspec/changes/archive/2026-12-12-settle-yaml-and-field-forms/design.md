## Context

The README names YAML 1.2 only in *References*, which is informative. The
validator resolves values by the YAML 1.2 core schema, which is what its builder
guessed, and has its own code for that because its library, like many, reads some
values by YAML 1.1. A technes version can't be changed once it is shared, so a
value that is wrong by the rules chosen here has to be caught before that.

## Goals / Non-Goals

**Goals:**
- One answer to whether a value is a string, whatever parser is used.
- Every example in the README stays as it is, apart from those that were wrong.

**Non-Goals:**
- A style for YAML. Quoting, indentation, flow style and aliases are free.
- A way for old parsers to pass. The text says what they get wrong.

## Decisions

**The YAML 1.2 core schema.** It is the schema that the YAML 1.2 specification
recommends as the default. By it a plain value is null, a boolean, an integer, a
number or a string, and never a date, so every `timestamp` in the examples is a
string as written. A program whose parser follows YAML 1.1 has to read the plain
text of a value, and an informative note says so and names the usual cases:
dates, `no` and `yes`.

Alternatives considered:
- *The failsafe schema, where every plain value is a string.* `- 4821` would then
  be fine and nothing would need quotes. But few parsers offer it, and the
  index's `count` is a number.
- *Accept a number or a date where a string is wanted.* Forgiving, but `1.10` and
  `0x10` come back from a parser as other values than were written, and these
  strings are compared character for character.

**One document, one mapping, no key twice.** YAML already says keys are unique, and
many parsers keep the last one silently. In `source` that could change whose act
it is. This holds at any depth.

**Null is a breach.** `drawn_from:` with nothing after it usually means "none". But
the two lists exist so that "none" is said on purpose, and a null is also what a
failed template leaves.

**Blank is empty, repeats are a warning.** An entry of white space names nothing.
A repeated entry is harmless and its meaning is plain, so it is a SHOULD NOT.
`supersedes` keeps its stricter rule.

**A `standing` key is a breach.** The text already forbids recording a version's
standing in its files. In `technes.yaml` that can be checked, and since a breach
is now any departure from a MUST NOT that the files show, the key is one. Standing
written in words in `SKILL.md`, or in a comment, can't be told from other text and
isn't checked.

**One form of `timestamp`.** Acts are ordered by it, and with a single form the
order of the text is the order of time. RFC 3339 also allows lowercase letters
and second 60. Few languages can hold a leap second, none is expected, and a
writer at one can write 59.

**The example's id.** A workspace's id has no meaning beyond being its own, and
nothing compares it with an act's. It is replaced because a reader took the date
for a rule they had missed.

## Risks / Trade-offs

- [Someone writes an identifier such as `4821` without quotes] → The validator
  names the entry and its type, and the text gives this case as its example.
- [A harness with a YAML 1.1 library writes or reads a date wrongly] → The note
  says what to watch for. Written text is what counts, not the parsed value.
- [A shared skill with a `standing` key has a breach that can't be put right] →
  Nothing has been released, and validating before sharing catches it.

## Open Questions

None.
