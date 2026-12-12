## Context

A workspace's lineage is closed: every `supersedes` names a version that is
there, and a validator reports one that isn't. That check is how a deleted
version is noticed, so it is worth keeping strict. Skills, though, are made to
be copied, and they arrive in two forms: ordinary Agent Skills that have never
heard of technes, and technes skills with a lineage from another workspace.

The version digest covers a directory's files and not its path, and needs
nothing of technes in them. So it can be computed for any skill, anywhere, and
is the same wherever the same files are.

## Goals / Non-Goals

**Goals:**
- From any version, a reader can see what outside source it came from.
- The workspace's own lineage stays complete and checkable.
- Bringing a skill in gives it no standing.

**Non-Goals:**
- Following an original for updates.
- Deciding whether a source can be trusted. Naming a source doesn't vouch for
  it.
- Licensing. Agent Skills has a `license` field for that.

## Decisions

**A separate field, because it says something different.** `supersedes` means
*use this instead of that*. `adapted_from` means *this was made from that*, and
leaves the original where it was.

Alternatives considered:
- *Let `supersedes` name outside versions.* It would claim that a copy replaces
  its original, and a validator could no longer tell a foreign version from a
  deleted one.
- *Put it in `drawn_from`.* That list is for what happened. A skill is not a
  happening, and the last change settled that documents don't belong there.
- *Put it in `rests_on`.* A skill isn't a claim and can't be withdrawn as one.
- *Record it in the workspace instead.* It would not travel with the skill when
  that is copied on.

**A copy is a new version, even when nothing was changed.** It can't be kept
exactly as it came. An ordinary skill has no declaration and no `technes.yaml`,
and a technes skill may have a `supersedes` and a version number that make no
sense here. So bringing one in always writes a new version of this workspace,
with its own `technes.yaml`. The digest of the original in `adapted_from` is
what keeps the copy honest: anyone with the original can compare the two.

Alternative considered: *an `imported` marker that relaxes the rules for a
verbatim copy.* It would preserve the files, but every reader would need a
second set of rules for versions whose lineage isn't expected to resolve.

**The digest is part of the reference, and optional.** An entry may end in
`@sha256:<digest>`, the form a version reference already has. A URL of a
repository or a server can return something else tomorrow, and the digest says
what was copied. It is a SHOULD, because a harness that adapts a skill it only
read may not have all its files.

**Reasons are the new version's to state.** Whoever brings a skill in may carry
over the entries of its `rests_on` and `drawn_from` that the new version relies
on. They aren't inherited: a claim id from another workspace may mean nothing
here, and is then unresolved, which is already not a fault. The original's own
reasons can still be reached through `adapted_from`.

**A change in the original is not staleness.** Staleness means a reason was
withdrawn. A new release is not that, and reporting it as that would teach the
person to ignore the report. Taking in an update is a new version that names
the original again.

**A later version doesn't repeat it.** `v2` names an original only when
something was taken from it for `v2`. The lineage walk reaches `v1` and shows
its `adapted_from` there.

**A skill checked alone gets the benefit of the doubt.** A skill in someone's
download folder has no workspace to look in, and may carry a perfectly good
`supersedes`. Its form is checked, and its target reported as unresolved. In a
workspace, a missing target is still an error.

## Risks / Trade-offs

- [A harness may put a copied skill on `trial` on its own initiative, since
  bringing it in counts as writing the version] → The profile says whose
  decision standing practice is, not what is safe to run. A host's own approval
  and its handling of untrusted content apply as before, and the README says
  so. Requiring the person's act for every `trial` of an adapted skill was
  considered, but a harness that omits `adapted_from` would escape it, so the
  rule would fall hardest on the honest.
- [A writer leaves `adapted_from` out] → It can't be checked. It is a rule for
  writers.
- [A `skill://` URI doesn't say which server it came from] → The README says to
  name the server as well, or to use the URL of the source.
- [Two optional fields about origins] → Each answers one question, and most
  versions have at most one.

## Open Questions

None.
