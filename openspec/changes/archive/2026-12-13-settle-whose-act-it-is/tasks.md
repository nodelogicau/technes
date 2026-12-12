## 1. The README

- [x] 1.1 *`ACT`*: what `source` holds, what may not be outside it, and what each
  name must be.
- [x] 1.2 *`ACT`*: when a writer names a `harness`, and who the `author` is of an
  act performed by hand.
- [x] 1.3 *`ACT`*: a validator should warn about a field the profile doesn't define.
- [x] 1.4 *Whose act it is*: how a harness tells which versions are its own, what it
  may do when the person asks, and that this isn't checked.
- [x] 1.5 *Status*: the number of questions still open.

## 2. The validator

- [x] 2.1 An unknown key in `source`, one of its keys outside it, and a `model`
  without a `harness` are breaches, and the file isn't an act.
- [x] 2.2 Warn about any other unknown field in an act.
- [x] 2.3 Tests for each new scenario that can be decided from the files.
- [x] 2.4 `cli/README.md`, and how items 25–28 and 32 were settled in
  `SPEC-FEEDBACK.md`.

## 3. Verify

- [x] 3.1 The README's example acts still check, and all of the validator's tests
  pass, with and without `skills-ref`.
- [x] 3.2 Each scenario in the deltas can be answered from the README alone.
- [x] 3.3 `openspec validate settle-whose-act-it-is --strict`.
- [x] 3.4 With the maintainer's agreement, close issue #5 once this is on `main`.
