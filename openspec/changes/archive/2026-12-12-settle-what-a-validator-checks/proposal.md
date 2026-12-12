## Why

The text says a validator reports each breach and that a warning isn't one, but
not what makes a thing one or the other, or which source decides what a valid
Agent Skill is. Two validators can follow it and disagree about the same files.
This is [#2](https://github.com/nodelogicau/technes/issues/2): items 1–6, 16 and
17 of `cli/SPEC-FEEDBACK.md`, two of them blocking. The remaining issues depend
on the answer.

## What Changes

- **What a breach is.** Files that depart from a MUST, or from a plain statement
  in a normative section of what a file, path, field or value is. A SHOULD that
  isn't followed is a warning, and so is something that may be wrong but that the
  files can't show.
- **Three answers, not two:** valid, not valid, and *no verdict*, for a skill or
  workspace that follows a version of the profile the validator doesn't
  implement. Otherwise a validator follows the rules for readers.
- **The text of the Agent Skills specification decides** what a valid Agent Skill
  is, at a named revision, and not its reference validator. A frontmatter field
  it doesn't define is a warning. **BREAKING** for the validator, which reports a
  breach today.
- **Every skill in a workspace declares the profile.** One that doesn't is a
  breach of the workspace. It is not a version, has no standing, and is put right
  by declaring it or taking it out.
- **A workspace holds versions of its own `format` or an earlier one,** never a
  later one.
- **A path with a `SKILL.md` is a skill, and is checked on its own** wherever it
  lies. Otherwise a path with a `technes.yaml` is a workspace.

Out of scope: YAML types and field forms (#3), the index (#4), and other files
under `skills/` (#6).

## Capabilities

### New Capabilities

- `validation`: what a validator reports, as what, and what it gives a verdict on.

### Modified Capabilities

- `profile-declaration`: what a valid Agent Skill means, undeclared skills in a
  workspace, and versions of the profile that differ.
- `skill-versions`: a skill given by its own path is checked on its own.

## Impact

- `README.md`: *Conformance*, *Declaration*, *Skills from elsewhere*, *Version
  references*, *`technes.yaml` at the workspace root*, *References* and *Status*.
- `cli/`: the validator, its tests, its README, and `SPEC-FEEDBACK.md`.
- Issue #2, closed with the maintainer's agreement.
