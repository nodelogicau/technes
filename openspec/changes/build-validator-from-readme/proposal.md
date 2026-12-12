## Why

The profile claims that it can be implemented from its README and the Agent
Skills specification alone, and nobody has tried. episodes tested the same
claim by having a second reader written from its text, which raised twenty-five
points where the text was silent or ambiguous. Those are cheap to settle before
`technes/0.1` is declared and expensive afterwards, when a change that makes a
valid skill invalid needs a new version.

## What Changes

- **A condition for declaring `technes/0.1`,** stated in *Status*: a validator
  has been built from this text alone, and every question it raised is settled.
- **A validator,** `technes validate`, in this repository under `cli/`, in Go as
  the family's other tools are. It reads a skill or a workspace, checks every
  rule that can be checked from the files, and changes nothing.
- **It is built blind.** Whoever builds it, person or agent, works from the
  README at a fixed commit and the Agent Skills specification, in a directory
  outside this repository, and doesn't see `openspec/`, the history, or the
  sessions that wrote the text. The finished code is then brought into `cli/`.
- **Every gap is written down** in `cli/SPEC-FEEDBACK.md`: what the text
  says, what the builder had to decide, and what the text should say.
- **Then it is compared** with the scenarios in `openspec/specs/`, which the
  builder did not see. Each disagreement is a fault in the text or in the
  validator, and is recorded as one or the other.

Out of scope: writing skills or acts, resolving references, reporting staleness,
an MCP server, releases and packaging. Settling what the validator finds is also
left to later changes, one for each group of questions.

## Capabilities

### New Capabilities

- `version-readiness`: what has to be true before a version of the profile is
  declared, and how the validator that tests the text is built and compared.

### Modified Capabilities

None. No rule of the profile changes here.

## Impact

- `README.md`: *Status* only, which also says that the README is the authority
  and the validator is one implementation of it.
- `cli/`: new, a Go module of its own under the MIT licence. The rest of the
  repository stays CC0.
- Raising issues on this repository is confirmed with the maintainer first.
- Findings are expected to lead to further changes to the README before
  `technes/0.1` is declared.
