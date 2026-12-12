## Context

A version reference is `<skill-path>@sha256:<digest>`, and the skill path
contains the name. `supersedes` holds one, and it must be the previous version
of the same skill. Agent Skills ties the name to the directory, so a rename is
always a new path, and the chain can't follow it.

## Goals / Non-Goals

**Goals:**
- From any version, a reader can walk back to everything it came from, across
  names.
- Renaming, merging and splitting need no new file, act or field.
- A new name can't acquire standing or reasons without anyone deciding so.

**Non-Goals:**
- Skills that come from outside the workspace. See *Open Questions*.
- Redirecting an old name to a new one when a host asks for it.

## Decisions

**One field, not a second one.** "This replaces that" is the same statement
whether or not the name changed. A separate `renamed_from` or `merges` would
make every reader join two fields to walk one lineage, and would ask writers to
classify a change that is often a bit of each.

Alternatives considered:
- *A rename record in the workspace, outside the skill.* Lineage would then not
  travel with the skill, unlike the rest of its reasons.
- *A stable skill id that survives renaming.* It would need somewhere to live,
  a rule for which side of a merge keeps it, and agreement between copies. The
  version reference already identifies a version exactly.

**A string for one, a list for two or more.** Most versions replace one other,
and stay readable. intentions does the same for a terminus refined into
several: a single successor is an id, never a list of one. Having one form for
each case keeps files from differing for no reason.

**The chain within a name stays strict.** `v<n>` still names `v<n-1>` of its own
name, so no version is skipped, and it names no other version of its own name.
It may add versions of other skills, at most one of each: earlier ones are
reached through that one.

**`v1` may supersede, but only another skill.** That is what makes a rename. A
`v1` with no `supersedes` is a skill that started from nothing.

**Cycles need no rule.** A reference holds the digest of the version it names,
and a version's own digest covers its `technes.yaml`. Two versions that each
name the other can't both be written. A walk therefore ends, though it can
reach one version by two routes, and a reader reports it once.

**Standing doesn't follow the name.** A renamed skill may be word for word the
same, so carrying its standing over is tempting. But the same field also covers
merges and splits, where the new skill is something the person has not seen, and
a harness can write a `supersedes` by itself. If standing followed it, a harness
could make its own draft standing practice by claiming to replace one. The
person makes two decisions, the new name in and the old one out, and an
implementation can offer them as one step that writes two acts.

**Reasons don't follow either.** Each version lists its own, as it does within a
name. Otherwise a merge would rest on claims behind steps it dropped, and go
stale over them.

**Undoing a rename is another version.** `search-web/v4` can supersede both
`search-web/v3` and `web-search/v1`. The old name isn't reserved or closed.

## Risks / Trade-offs

- [After a rename, both names can be `standing` at once] → Both are what the
  person decided until they decide otherwise. The README suggests that an
  implementation point it out and offer to retire the old one.
- [A harness supersedes a skill the person settled on] → It may, as it already
  may within a name. Superseding changes nothing about the old skill.
- [A field that is a string or a list is a little more work to read] →
  Accepted, for the common case staying plain.
- [A merge can name a version that was later improved under its old name] →
  The reference says what was actually merged. Taking in the improvement is a
  new version.

## Open Questions

- How does a skill copied or adapted from somewhere else say where it came from?
  Its original isn't in the workspace, so `supersedes` can't name it, and it
  isn't replaced, since it carries on where it was. A copied technes skill may
  also arrive with a `supersedes` that nothing in the new workspace answers,
  which a validator now reports. This is a different question from renaming,
  and is recorded in *Status* for a later change.
