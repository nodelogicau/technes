## Context

Acts are kept by month. Once an act is minted two or more months after a month,
that month is sealed, its entries move to a segment, and the segment never changes.
The root index keeps each sealed month's count, so that a program can check a month
by listing it.

Earlier changes settled three things this rests on: a breach can be put right, a
file that is not an act may be removed, and an index that is missing or has yet to
take in an act is not a breach. The last was added so that a new rule about plain
statements didn't decide it by accident. This change gives it its place.

## Goals / Non-Goals

**Goals:**
- Ordinary work between rebuilds never makes a workspace invalid.
- No act is missed because of its file's name.
- A removed act shows, and a late one can be taken in.

**Non-Goals:**
- A command that rebuilds. The validator only reads.
- Showing the removal of an act whose month has no segment. Only the history of
  whatever keeps the workspace can.

## Decisions

**Pass over names that begin with a dot.** It covers `.gitkeep`, `.DS_Store` and
what editors leave. Everything else that isn't an act stays a breach.

Alternatives considered:
- *Ignore whatever isn't named `act_….yaml`.* A person's `retired` act saved as
  `act_….yml` would be passed over in silence, and the skill would stay in use.
- *Allow nothing, as now.* Then a new workspace can't be kept in git until its
  first act, and opening a directory on a Mac breaks validation.

**Behind or contradicting.** The index can be rebuilt from the acts, so for an open
month the acts are right and the index is merely behind: an entry that is missing,
left over or different. For a sealed month the segment is the only witness to what
was there. A difference means that something happened to the acts, which a rebuild
must not hide.

**A first segment can be late.** A branch from October that merges in December into
a workspace with no October acts looks like an index nobody has rebuilt, and
nothing is lost by treating it as one. A segment exists so that what was read from
it stays true, and there was none to read. Giving every empty month a segment with
a count of 0 would detect this, for a file a month and no benefit.

**A segment may be written anew when it loses nothing.** The remedy for a late merge
was to give the late acts new ids before merging. Once they are shared they can't
be changed, and the workspace would be invalid for good. Writing the segment again
with the late acts added keeps everything it said. It is done only when someone
asks, so a rebuild that meets a difference still stops and names it. If an act it
listed is gone or differs, this isn't allowed: the act is put back as it was.

Alternative considered: *let any rebuild do this.* Then nobody would learn that a
branch had been open for two months, and nobody would look at what came with it.

**The segment names the files.** A count can show that something differs and not
what. Comparing the month's file names with the segment's ids does. Where the
segment's file is missing, the report names every file in the month.

**Only acts seal.** This follows from what an act is. A malformed file with an id in
February doesn't seal December. A program that works out sealed months has to know
that the files are acts, which a rebuild already checks. If a month that isn't
sealed has a segment, the next act written in it would contradict the segment, so
the segment is removed and the month's entries go back to the root.

**Both lists always there.** An index is written by a program, so there is no cost
to saying `[]`, and a missing `entries` is then a sign of a cut-off file. Keys the
profile doesn't define are passed over at the top of an index file, as everywhere,
and not in an entry, which mirrors exactly four.

## Risks / Trade-offs

- [An act's file is saved under a name that begins with a dot] → It is passed over.
  Programs write acts, and an editor's temporary copy is the usual such file.
- [Someone removes an act and writes the segment anew to hide it] → A rebuild must
  refuse. Someone who edits files by hand can do it, and the history shows it.
- [A program that kept a copy of a segment misses the late acts] → The root's
  `count` changes with it, and the rule is to compare that first.

## Open Questions

None.
