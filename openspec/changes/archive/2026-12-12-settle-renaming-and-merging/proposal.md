## Why

Versions are chained within one name: `v3` supersedes `v2`, and `v1` supersedes
nothing. So a skill that takes a better name starts again with no history, and
one that folds two others together can't say so. The lineage breaks at exactly
the point where a person would ask what happened to the old skill. This changes
the shape of a field, so it should be settled before `technes/0.1` is declared.

## What Changes

- **`supersedes` can cross names.** A version may name a version of another
  skill that it replaces, as well as the one before it under its own name. A
  first version may have a `supersedes` when it replaces a skill of another
  name.
- **It can name more than one.** One version is written as a string, as now.
  Two or more are written as a list.
- That covers each case with one field:
  - a **rename** is a first version under the new name that supersedes the last
    under the old;
  - a **merge** is a version that supersedes versions of two or more skills;
  - a **split** is two skills that each supersede the same version.
- **Nothing is passed on.** A new name has no standing until an act gives it
  one, the old skill keeps its standing until an act changes it, and the
  reasons of a superseded version are not reasons of the new one.
- **Lineage is a graph, with no cycles.** Walking it reaches every version a
  skill came from, whatever its name.
- The open question is removed from *Status*, and a narrower one is added: how
  a skill copied or adapted from somewhere else says where it came from.

A skill that is valid under the current draft stays valid.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `skill-versions`: `supersedes` may name versions of other skills, and more
  than one; what superseding does not pass on.

`skill-standing` is unchanged. Retiring the old name is an ordinary act, under
the rules already there.

## Impact

- `README.md`: *`technes.yaml`*, *Versions*, *Serving over MCP* and *Status*.
- A reader that walks lineage has to accept a string or a list. No
  implementation exists yet.
- No file or layout changes, and the worked example and its digests stay as
  they are.
