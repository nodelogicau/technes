## Why

The validator that met the condition for `technes/0.1` has moved to a repository of
its own, `nodelogicau/technes-cli`, with its history, and v0.1.0 of that tool is
released. The copy in `cli/` no longer changes, so it can only drift from the tool
people install. The tag `v0.1` keeps it as it was when the version was declared.

## What Changes

- **`cli/` is removed** from `main`. Its history stays in this repository and in
  `technes-cli`.
- ***Status* links to the validator at tag `v0.1`,** where it met the condition, and
  says that the tool now lives in `technes-cli`.
- ***Status* says that questions raised since are open.** Building the rest of the
  tool raised more, listed after the 41 in `technes-cli`'s feedback; they are for a
  later version, and `technes/0.1` doesn't change.
- **No rule changes.**

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `version-readiness`: where *Status* links to the validator once it has left this
  repository.

## Impact

- `README.md`: *Status*.
- `cli/`: removed.
