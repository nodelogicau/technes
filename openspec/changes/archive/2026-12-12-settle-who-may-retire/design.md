## Context

A `standing` act is valid only as the person's own act (`source.author` equals
the workspace's `person`, with no `harness` and no `policy`) or as an act that
names a `policy`. Every other act is valid whoever writes it. Standing is
append-only, the latest act wins, and readers skip invalid acts.

The gap is in undoing. The profile's reasoning is avowal over attribution: a
practice is the person's because they took it up. Setting it aside is the same
kind of decision.

intentions has already settled the same question for its termini: a firm
terminus is retired only by the person's own act, and a harness may retire a
tentative one only when it wrote it. This change follows that, and also admits
a policy, as technes does for `standing` acts.

## Goals / Non-Goals

**Goals:**
- A person's decision about a version stands until they, or a policy of
  theirs, change it.
- A validator can check this from the acts alone.
- A harness can still tidy up its own failed attempts unprompted.

**Non-Goals:**
- Making a harness run a skill. Standing says what the practice is, not that it
  must be followed when it is failing.
- How a policy is written or evaluated.
- Shared workspaces with more than one person, which stays an open question.

## Decisions

**One rule, for any decision, not only for `standing`.** Call an act a
*decision* when it is the person's own act or names a policy. The rule: a
`standing` act must be a decision, and once a version has a valid decision,
every later act for it must be one too.

Alternatives considered:
- *Guard only the step out of `standing`.* This answers the question as asked,
  but leaves a way round it. The person retires a skill, the harness writes
  `trial`, and the skill is in use again. The person's "no" deserves what
  their "yes" gets.
- *Let a harness demote to `trial` but not retire.* This treats demotion as a
  safety measure. It still replaces the person's decision with the harness's,
  and the harness has a safer course that needs no act: stop, and say so.
- *Leave it open and rely on the act showing who did it.* A record of who undid
  a decision is not consent to undoing it.

**Validity depends on the acts before it.** Acts are taken in the order already
defined, by `timestamp` and then `id`. Each is checked against the valid acts
before it, and an invalid one is skipped. Two readers of the same files always
agree. It also settles merges: when one branch has the person's `standing` and
another a later `retired` from the harness, the harness's act is invalid after
the merge and the decision holds.

**A harness may retire what it wrote and nobody decided about.** Most drafts
fail. Asking the person to retire each one would train them to stop reading.

**A policy may act on staleness.** The README forbids writing an act only
because a version became stale. Read strictly, that also forbids a person from
deciding in advance that stale skills go back on trial. The rule becomes: no
act because of staleness, except under a policy.

**The index is unchanged.** Whether an act is valid now depends on `source`,
`policy` and earlier acts, and the index mirrors neither of the first two. A
reader uses the index to find a version's acts and reads those files. A version
has few acts, and adding a field would put who decided what into sealed
segments to save opening them.

## Risks / Trade-offs

- [A standing skill turns out harmful and the person is away] → A harness need
  not run it. It can report it, and draft and try a replacement, with no act on
  the standing version. A person who wants more can set a policy.
- [A person who puts a version back on `trial` must also be the one to retire
  it] → Accepted, as the price of one rule. The harness can write a new version
  and run the trial on that.
- [Validity is no longer a property of one file] → It depends only on the acts
  of the same version, which are few. A validator names both the invalid act
  and the decision it would have undone.
- [An act added late with an earlier `timestamp` can make a later act invalid]
  → Standing is derived and never stored, so the next read is right, and the
  validator reports the act.
- [A harness can still omit its name and pose as the person] → Unchanged. No
  validator can check it, and it remains a rule for writers.

## Open Questions

None.
