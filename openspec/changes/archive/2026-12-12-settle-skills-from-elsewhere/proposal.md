## Why

Most skills a harness uses were written by someone else. The profile has no way
to say that one was copied or adapted from outside the workspace, so a person
asking why their harness works this way reaches a first version with no past. A
technes skill copied in as it stands is worse off: its `supersedes` names
versions the workspace doesn't have, which a validator reports. Both affect
what a valid skill looks like, so they should be settled before `technes/0.1` is
declared.

## What Changes

- **A new optional field, `adapted_from`,** in a skill's `technes.yaml`. It
  names what the version was made from and does *not* replace. `supersedes`
  keeps its meaning: what the version replaces.
- **It is an opaque reference,** like those in `rests_on`, and can carry the
  digest of the original, so that a reader can tell exactly which files were
  copied. One is a string, and two or more are a list, as for `supersedes`.
- **A skill brought in is a new version here.** It takes the next number under
  its name, gets a `technes.yaml` of its own, and names the original in
  `adapted_from`. An original's `supersedes` is not carried over.
- **Nothing comes with it.** It has no standing until an act here gives it one,
  and later changes to the original neither change it nor make it stale.
- **It works within a workspace too,** for a skill based on another that carries
  on being used.
- **A skill checked on its own** is not failed for a `supersedes` whose target
  can't be looked up. Inside a workspace the check is as strict as before.
- The open question is removed from *Status*.

A skill that is valid under the current draft stays valid.

## Capabilities

### New Capabilities

- `skill-origins`: how a version names what it was adapted from, how a skill is
  brought into a workspace, and what does not come with it.

### Modified Capabilities

- `skill-versions`: adds that a superseded version must be in the workspace, and
  that a skill checked outside one is not failed for it.

## Impact

- `README.md`: *`technes.yaml`*, *Versions* (with a new section), *Version
  references*, *Serving over MCP* and *Status*.
- One optional field. No file or layout changes, and the worked example and its
  digests stay as they are.
