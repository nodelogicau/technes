## Why

The index is behind its acts whenever an act has been written and it hasn't been
rebuilt, and the text says little about that, or about what a segment protects.
It also has no remedy for a late merge that is already shared. And a
`.gitkeep`, which git needs to keep an empty `acts/`, makes a workspace invalid.
This is [#4](https://github.com/nodelogicau/technes/issues/4): items 34–39 of
`cli/SPEC-FEEDBACK.md`, with the last blocking point.

## What Changes

- **Dotfiles under `acts/` and `index/` are passed over.** They are neither acts
  nor counted. Anything else under `acts/` that isn't an act is still a breach,
  so that a misnamed act is never missed.
- **Behind is a warning, contradiction is a breach.** An index that is missing, or
  that differs from the acts of an open month, is out of date. One that disagrees
  with a sealed month, or isn't in the form described, is a breach.
- **A segment protects what it lists.** A sealed month with acts and no segment is
  only out of date, however the acts got there.
- **A late merge can be put right after it is shared.** Asked to, a rebuild may
  write a segment anew when every act it listed is still there unchanged. An act
  that is gone is put back instead.
- **A report names the files a segment doesn't list, and the ids it lists that have
  no file,** and an entry that differs from its act.
- **Only acts seal a month.** A file that is not an act seals nothing. A segment
  for a month that isn't sealed is a breach, and is removed. **BREAKING** for the
  validator, which only warns of one.
- **`segments` and `entries` are always there,** `[]` when empty. **BREAKING** for
  the validator, which accepts an index without them.

Out of scope: files the operating system adds to a version, and other files under
`skills/` (#6).

## Capabilities

### New Capabilities

- `act-index`: what the index holds, when a month is sealed, and what a validator
  and a rebuild do when they disagree with the acts.

### Modified Capabilities

- `skill-standing`: dotfiles under `acts/` are passed over.

## Impact

- `README.md`: *`ACT`*, *Sharding*, *`index.yaml`* and *Status*.
- `cli/`: the validator, its tests, its README, and `SPEC-FEEDBACK.md`.
- Issue #4, closed with the maintainer's agreement.
