## Why

Making a skill standing practice is the person's act, but nothing says whose
act it is to undo that. As the README is written, a harness can retire a skill
the person settled on, or put it back on trial, on its own initiative, and the
act is valid. The person's decision then lasts only until the harness disagrees
with it. The README lists this first among its open questions, and it changes
which acts are valid, so it should be settled before `technes/0.1` is declared.

## What Changes

- **What the person decided, only the person changes.** Once a version has an
  act by the person, or under a policy they set, every later act for that
  version must also be one or the other. A harness can't retire or demote a
  standing skill on its own initiative, and can't put back into use one the
  person retired.
- **A harness may retire its own attempts.** For a version it wrote and the
  person has not decided about, a harness may write `retired` as well as
  `drafted` and `trial`.
- **Current standing comes from valid acts.** Acts are read in order and an
  invalid one is skipped, so a harness's attempt to undo a decision leaves the
  standing as it was, and a validator reports it.
- **A policy may answer staleness.** Staleness still changes nothing by itself.
  A policy the person set may say that a stale skill is retired or put back on
  trial, and the act names it.
- **What a harness does instead** is said, informatively: stop and tell the
  person, or draft and try a new version.
- The open question is removed from *Status*.

This makes some workspaces that are valid under the current draft invalid. No
version is declared and no implementation exists, so nothing needs migrating.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `skill-standing`: adds the rule that a decided version is changed only by the
  person or their policy; lets a harness retire its own undecided versions; and
  derives current standing from valid acts only.

`skill-staleness` is unchanged. It already says that changing standing remains
an act under the standing rules, which a policy is.

## Impact

- `README.md`: *Standing* (*Current standing*, *Whose act it is*,
  *Retirement*), *Staleness*, *`index.yaml`*, *Relation to Other Formats*
  (intentions), *Design Principles* and *Status*.
- No field, file or layout changes.
