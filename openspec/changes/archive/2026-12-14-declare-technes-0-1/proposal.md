## Why

The README says that `technes/0.1` will be declared once a validator has been built
from its text and the Agent Skills specification alone, and every question that raised
is settled. Both are done: the validator is in `cli/`, and each of the 41 items in
`cli/SPEC-FEEDBACK.md` says how it was settled. A tool that writes and serves technes
skills is next, and it needs a text that doesn't move under it.

## What Changes

- **The README declares `technes/0.1`,** in its banner and in *Status*, which says how
  the condition was met.
- **The text at tag `v0.1` is the declaration.** A later edit to `main` doesn't change
  what `technes/0.1` means.
- **The README says which edits need a new version,** and which may be made under this
  one.
- **No rule changes.** What was valid before is valid after.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `version-readiness`: what a declaration says, which text it declares, and which later
  edits need a new version.

## Impact

- `README.md`: the banner, *Conformance* and *Status*.
- The tag `v0.1`, on the commit that archives this change. The declaration takes effect
  when the tag is pushed.
- `cli/` is unchanged. It moves to a repository of its own in a later change, so the
  tag holds the validator that met the condition.
