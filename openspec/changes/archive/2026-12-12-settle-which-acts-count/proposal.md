## Why

A workspace can hold an act that has no effect, and the text doesn't say fully
which acts those are, what standing is left when a version's files have changed,
or how the workspace becomes valid again, since no act may be edited or removed.
Two ordinary branches can merge into a workspace that fails validation for good.
Building the validator found this
([#1](https://github.com/nodelogicau/technes/issues/1): items 20–24 and 29–31 of
`cli/SPEC-FEEDBACK.md`), and three of the eight points are blocking.

## What Changes

- **Three kinds of act that don't count, each with its own remedy.**
  - A file under `acts/` that doesn't have an act's form, or isn't where its id
    puts it, **is not an act**. It is a breach, and it is removed.
  - An act that names files which aren't there is about **other files**. It is a
    breach, and the files it names are restored.
  - An act that wasn't its author's to write is **invalid**. It has no effect and
    stays in the history. A validator warns about it, and the workspace can still
    be valid. **BREAKING** for a validator, which reports a breach today.
- **Standing belongs to the files, not the path.** If a version's files are
  changed, acts about the earlier files give the new ones no standing.
- **An act or a version is written once it is shared.** Until then whoever wrote
  it may correct or drop it. Nobody but the person may redo the person's own
  decision about files that have changed.
- **An act dated more than a day ahead is not an act.** Otherwise a wrong clock
  outranks everything the person decides until that date.
- **Two small points:** a report about an act that follows several decisions
  names the latest, and the "newest" `standing` version is the one with the
  highest number.
- **The validator follows,** in the same change, with the feedback items marked
  as settled.

Out of scope: files under `acts/` that were never meant as acts, such as
`.gitkeep`, and the index (#4); misspelt or missing `harness` and who wrote a
version (#5); files the operating system adds to a version (#6).

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `skill-standing`: which acts count, what is reported about the rest, and which
  files a standing is for.
- `skill-versions`: when a version counts as written, and what a change to its
  files does to its standing.

## Impact

- `README.md`: *Versions*, *Version references*, *`ACT`*, *Current standing*,
  *Whose act it is*, *Sharding*, *`index.yaml`* and *Status*.
- `cli/`: the validator, its tests, its README, and `SPEC-FEEDBACK.md`.
- Issue #1, closed with the maintainer's agreement.
