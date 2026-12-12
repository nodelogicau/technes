## Why

Harnesses now write and revise their own skills as they learn to use their
tools, and the MCP Skills extension (SEP-2640) serves those skills back to
hosts. That is procedural memory accumulating without its reasons: a skill
says what to do, never why, from what experience, or on whose say. When the
experience it was learned from turns out wrong, nothing notices, and the
person who delegated the work can't see why the harness does what it does.

[Forgetting](https://forgetting.fyi/#procedural) argues that procedural memory
needs a way back to its reasons rather than a format of its own, and that the
family's existing formats already hold those reasons: claims for what was
learned, episodes for what happened. What is missing is the binding: how a
skill names its reasons, how it changes, and who decides it is the way things
are done. That is a profile of Agent Skills, not a new format, and it belongs
in neither particulars nor episodes because it refers to both.

## What Changes

- `README.md` becomes the profile's specification, in the shape of the
  family's other READMEs: The Problem, Purpose, The Approach, Conformance,
  the objects, File Layout, Design Principles, Status, References.
- **Declaration.** A conforming skill declares the profile in its frontmatter
  `metadata`, as a string, because Agent Skills restricts `metadata` to
  string values.
- **Reasons.** A skill carries a `technes.yaml` file at its root naming, by
  reference, the claims it rests on, the episodes it was drawn from, and the
  version it supersedes. A skill never copies a claim's or an episode's
  content.
- **Immutable versions.** A version's files never change. A change to a skill
  is a new version that supersedes the old.
- **Standing.** Whether a skill is drafted, on trial, standing practice or
  retired is kept outside the skill, as append-only acts in a technes
  workspace. Making a skill standing practice is the person's act, or an act
  under a policy the person set. Retiring keeps the skill and its trace.
- **Staleness.** A reader reports a skill as stale when a claim it rests on is
  retracted.
- **Standalone.** The profile is implementable from its README and the Agent
  Skills specification alone. References into particulars and episodes are
  opaque; resolving them is informative.

Out of scope: the registry server (MCP tools for writing and searching skills,
and the Skills extension surface for serving them), a benchmark, and a
landing site. Each is a later change.

## Capabilities

### New Capabilities

- `profile-declaration`: how a skill declares that it follows technes, and
  which version.
- `skill-reasons`: the `technes.yaml` file and the references it carries.
- `skill-versions`: immutability of a version and supersession between
  versions.
- `skill-standing`: the standing lifecycle as acts, and whose act each
  transition is.
- `skill-staleness`: when a reader reports a skill as stale, and what it does
  not treat as staleness.
- `standalone-conformance`: what an implementation needs to conform, and the
  split between normative and informative text.

### Modified Capabilities

None. `openspec/specs/` is empty.

## Impact

- New repository. `README.md` is the specification and the only file this
  change edits beyond `openspec/`.
- No implementation exists. The particulars and episodes READMEs are not
  changed; the profile cites them.
- The Forgetting paper's change `answer-harness-procedural-memory` and this
  profile should land so that each can cite the other: the paper for the
  reasoning, the profile for the mechanics.
