## 1. The README

- [x] 1.1 *Conformance*: every file the profile defines is one YAML 1.2 document,
  read by the core schema, with a note on YAML 1.1 parsers.
- [x] 1.2 *Conformance*: a field with nothing after it is null, and an empty list
  is `[]`.
- [x] 1.3 *Declaration*: no leading zeros in the version.
- [x] 1.4 *`technes.yaml`*: blank and repeated entries, an identifier that has to
  be quoted, and no `standing` key. *Standing* says the same.
- [x] 1.5 *`ACT`*: the one form of `timestamp`.
- [x] 1.6 *`technes.yaml` at the workspace root*: the form of `workspace.id`, and
  an example id older than the example acts.
- [x] 1.7 *`index.yaml`*: the example root lists all three acts of the layout.
- [x] 1.8 *Status*: the number of questions still open.

## 2. The validator

- [x] 2.1 A `standing` key is a breach, and so is a leap second.
- [x] 2.2 An entry that is only white space is a breach, and a repeated one a
  warning.
- [x] 2.3 A key twice is a breach at any depth, also under keys the profile
  doesn't define.
- [x] 2.4 The copied examples, and tests for each new scenario.
- [x] 2.5 `cli/README.md`, and how items 7–9, 11, 12, 33, 40 and 41 were settled
  in `SPEC-FEEDBACK.md`.

## 3. Verify

- [x] 3.1 The README's examples check, read by the core schema, and the ids and
  timestamps in the example workspace agree with each other.
- [x] 3.2 Each scenario in the deltas can be answered from the README alone.
- [x] 3.3 All of the validator's tests pass, with and without `skills-ref`.
- [x] 3.4 `openspec validate settle-yaml-and-field-forms --strict`.
- [x] 3.5 With the maintainer's agreement, close issue #3 once this is on `main`.
