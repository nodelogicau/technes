## Context

Acts are append-only, and the current standing is that of the latest valid act.
*Invalid* was defined only for the two rules about whose act it is, and a
validator had to report such an act. Since a workspace is valid only when there
is no breach to report, and an act can't be removed, one such act made it invalid
for good.

It needs no mistake. The person makes a version `standing` on a branch on 1
December, a harness puts it on `trial` on `main` on 3 December, each is allowed
where it was written, and the merge makes the second invalid.

## Goals / Non-Goals

**Goals:**
- Every implementation works out the same standing from the same files.
- Files nobody approved are never shown as `standing`.
- A workspace written by correct writers is always valid, whatever was merged.

**Non-Goals:**
- Stopping a writer who means to deceive. The text says what can't be checked.
- The index, and stray files under `acts/` (#4).

## Decisions

**Sort by remedy.** What matters about an act that doesn't count is what can be
done about it:

| What is wrong | Called | Reported as | Remedy |
|---|---|---|---|
| Its form, its place, or a date far ahead | not an act | breach | remove it |
| It names files that aren't there | about other files | breach | restore them |
| It wasn't its author's to write | invalid | warning | none needed |

A breach is then something that can be put right, and a warning something a
correct workspace may hold.

**An invalid act is a warning, under both rules.** The act has no effect, so the
standing is right without doing anything. It stays in the history, marked, and
the person still sees that a harness overstepped.

Alternatives considered:
- *A breach when a harness makes its own version `standing`, and a warning only
  for an act that follows a decision.* Only the second can come from a merge, so
  this would let a check on a branch stop the first. But an act that got past
  the check would leave the workspace invalid for good, and it does no harm. A
  project that wants to stop it can refuse a change that adds a warning.
- *A new act that answers a faulty one and clears the report.* It keeps
  everything, and adds a field and a kind of act to solve what a warning solves.

**A malformed file is not an act, so it may be removed.** "Acts are only ever
added" protects the record of what was decided. A file with no readable `id`,
`standing` or `timestamp` records no decision anyone can rely on, and it never
counted. It is removed, not repaired: repairing it could bring a decision into
effect that the person has not seen take effect. Whoever wrote it writes a new
act if it is still wanted. A rebuild doesn't seal a month that holds such a file,
so it can't be fixed into a segment.

**An act about other files stays a breach.** The digest differs because the files
were changed, or because the digest was wrong when written. Nobody can tell which
from the files, and treating it as a mistake would give a way to excuse changed
files. The remedy for the first is to restore the files. The second is caught by
validating before the act is shared.

**Standing is for a path and a digest together.** A version reference is already
both. An act whose digest isn't that of the files there says nothing about them:
it gives them no standing, and a decision in it binds no later act. A harness
that edits a `standing` version and then writes `trial` gets a version on trial
and a reported breach, and never an approved one.

**Written means shared.** An act or a version is written once it is in a history
that others read or build on. With git, that is the branch that others branch
from. Before that its writer may correct or drop it, which is what renumbering a
version and giving late acts new ids already assumed. One limit: renumbering `v3`
to `v4` changes its `supersedes`, so its files change, and the person's own act
about `v3` was not about those files. It is dropped, and the person decides
again. A late act that only gets a new id still says the same thing about the
same files, so a harness may do that for any act.

**A `timestamp` more than a day ahead.** Such an act would be the latest until
its date, and a `retired` act written meanwhile would do nothing. Making it *not
an act* lets it be removed. A day covers clocks that differ and a local time
written as UTC, and limits the harm to that day. Below that a validator warns, as
now.

Alternatives considered:
- *Count it only once its date has passed.* A forgotten act would then undo a
  later decision on a day nobody expects.
- *Two months, as for an id.* That limit protects the open month. Two months of
  decisions with no effect is too long.

**The latest decision, and the highest number.** When an invalid act follows
several decisions the report names the latest, which is the one in force. A
reader that offers one of several `standing` versions offers the one with the
highest number. A person who goes back to an earlier version retires the later
one.

**The validator changes here.** It lives in this repository so that the text and
the code can change together. Its feedback keeps every item, and each settled one
gains a line saying how.

## Risks / Trade-offs

- [A workspace in which a harness approved its own skill passes validation] → The
  approval has no effect, the warning names it, and no reader shows the version
  as `standing`.
- [A wrong digest in a shared act is a breach that can't be put right] → Digests
  are computed, not typed, and validation shows it before the act is shared.
  Excusing it would excuse changed files too.
- [Removing a malformed file could hide that someone tried to decide something]
  → It stays in the history of whatever keeps the workspace, and the validator
  reports it until it goes.
- [If `person` is edited, every decision becomes a warning, not a breach] → Those
  versions lose their `standing`, so nothing is shown as approved that the new
  person didn't approve, and each warning names the act.
- [Whether an act is an act depends on the clock, for one dated ahead] → Only
  while it is a reported breach, which is when it should be removed.

## Open Questions

None.
