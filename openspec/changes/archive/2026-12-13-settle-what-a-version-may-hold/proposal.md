## Why

Looking at a version in a Mac's Finder can leave a `.DS_Store` in it. That changes
the version's digest, so a skill the person made `standing` no longer is on that
machine, though nothing it does has changed. The text also doesn't say what else may
lie under `skills/`, what becomes of a version that holds a link, or how far a
validator looks into references it must treat as opaque. This is
[#6](https://github.com/nodelogicau/technes/issues/6): items 10, 13, 14, 15, 18 and
19 of `cli/SPEC-FEEDBACK.md`, the last of the 41.

## What Changes

- **Three files that desktops add are not part of a version:** `.DS_Store`,
  `Thumbs.db` and `desktop.ini`. They are left out of the digest, and a reader
  doesn't serve or use them. Every other file counts, hidden ones and `__pycache__`
  included. **BREAKING** for a digest taken over one of the three.
- **Running a skill shouldn't write into its version,** and a writer takes a digest
  from the files it will share.
- **A version holds only regular files whose paths are UTF-8.** Paths are compared as
  they are, without normalising. A version that breaks this has no digest, and no
  reference matches it.
- **Every `SKILL.md` under `skills/` is in a version's directory.** Other files there
  are no part of the profile. A validator should warn about them, except those whose
  names begin with a dot.
- **A reader giving a lineage stops at a reference that doesn't match,** and says so.
- **`adapted_from` is never checked against the workspace,** whatever form an entry
  has. Naming the same version there and in `supersedes` is a warning.
- **A validator may warn about a reference that looks as if it grants access.** It
  isn't a breach, and the warning doesn't repeat the reference.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `skill-versions`: what a version holds and what its digest covers, what else may be
  under `skills/`, and where a walk stops.
- `skill-origins`: `adapted_from` is not checked against the workspace.
- `skill-reasons`: a validator may warn about a reference that grants access.

## Impact

- `README.md`: *Conformance*, *`technes.yaml`*, *Versions*, *Renaming, merging and
  splitting*, *Skills from elsewhere*, *Version references* and *Status*.
- `cli/`: the validator, its tests, its README, and `SPEC-FEEDBACK.md`.
- Issue #6, closed with the maintainer's agreement. Every question the validator
  raised is then settled. Declaring `technes/0.1` is a separate change.
