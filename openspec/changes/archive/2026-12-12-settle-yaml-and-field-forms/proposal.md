## Why

Many rules turn on whether a value is a string, and no normative section says by
which YAML rules that is decided. An unquoted `4821` or `2026-12-08` is a string
to one parser and a number or a date to another, so two validators can disagree
about the same file. This is the last fully open blocking point, and it is
settled with the small points of form around it
([#3](https://github.com/nodelogicau/technes/issues/3): items 7–9, 11, 12, 33, 40
and 41 of `cli/SPEC-FEEDBACK.md`).

## What Changes

- **Every file the profile defines is one YAML 1.2 document** in UTF-8, whose top
  level is a mapping, with no key twice in any mapping. Types are those of the
  YAML 1.2 core schema. `4821` is a number, so an identifier like it is quoted.
  `2026-12-08` and `no` are strings.
- **Nothing is not a value.** A field written with nothing after it is null, not an
  empty list or string. An empty list is `[]`.
- **An entry names something.** One that is only white space counts as empty, and a
  list SHOULD NOT name the same thing twice.
- **A skill's `technes.yaml` has no `standing` key.** **BREAKING** for the
  validator, which only warns today.
- **A `timestamp` has one form,** `2026-12-08T09:14:37Z`: uppercase `T` and `Z`,
  and no leap second. **BREAKING** for a `timestamp` that ends in `:60Z`.
- **No leading zeros** in the version of the profile, and **`workspace.id`** is a
  lowercase UUID version 7, said in the text and not only in an example.
- **The example workspace agrees with itself:** its id is older than its acts, and
  its index lists all three acts shown.

Out of scope: the types of `harness`, `model` and `source` (#5), which parts of the
index may be absent (#4), and file names that aren't UTF-8 (#6).

## Capabilities

### New Capabilities

- `file-format`: how the files the profile defines are written and their values
  read.

### Modified Capabilities

- `profile-declaration`: no leading zeros in the version.
- `skill-reasons`: empty lists, blank entries and repeated ones.
- `skill-standing`: no `standing` key in a skill's `technes.yaml`.

## Impact

- `README.md`: *Conformance*, *Declaration*, *`technes.yaml`*, *Standing*, *`ACT`*,
  *`technes.yaml` at the workspace root*, *`index.yaml`* and *Status*.
- `cli/`: the validator, its tests and copied examples, its README, and
  `SPEC-FEEDBACK.md`.
- Issue #3, closed with the maintainer's agreement.
