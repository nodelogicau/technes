## Context

`version-readiness` sets the condition, and the README repeats it. The family has a
precedent in `episodes/0.1`: the text at a tag is the declaration, and *Conformance* says
what a later edit may do.

## Goals / Non-Goals

**Goals:**
- Someone who opens the README can tell that 0.1 is declared, and which text it is.
- Someone who wants to change the text can tell whether that needs a new version.

**Non-Goals:**
- Changing a rule. Anything found while declaring is a change of its own.
- Showing that the profile helps. The condition is that it can be implemented from its
  text, and nothing more.

## Decisions

**Follow episodes.** A tag fixes the text, and edits that change no verdict may go on
under the same version. One pattern for the family is easier to rely on.

**The test for a new version names standing and digests as well as validity.** A change to
how a digest is taken, or to which acts count, leaves every file valid and still changes
what a person has approved. So an edit needs a new version when it would change a
version's digest, its current standing, or a verdict.

**Say what the validator was built from.** *Status* says that it was a draft, and links to
the record of what the builder read, and not only to the count.

**Don't cite the first trial.** It was seven runs by hand, on invented claims. It says
something about what a tool should do and nothing about whether the text is ready.

**Declare before the validator moves.** The tag then holds both the text and the
validator that tested it.

## Risks / Trade-offs

- *A fault is found in 0.1 after it is declared.* → A clarification may be made under 0.1.
  A fix that changes a verdict, a digest or a standing needs 0.2.
- *One implementation has read the text closely, and it only reads.* → A tool that writes
  versions and acts comes next. What it finds is recorded in the same way, and falls
  under the first risk.
