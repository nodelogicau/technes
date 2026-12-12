## Context

*Conformance* gives a validator one duty, to report each breach that can be
checked from the files, and one definition: valid means no breach. The change
before this one added a principle for acts: a breach is something that can be put
right, and a warning something a correct workspace may hold.

## Goals / Non-Goals

**Goals:**
- Two validators that follow the text give the same verdict on the same files.
- Skills people already have aren't refused for something no specification says.

**Non-Goals:**
- The same warnings from every validator. Only the verdict has to agree.
- A list of every check. The rules stay where they are stated.

## Decisions

**A plain statement of form is a rule.** Sentences such as "entries are sorted by
`id`" and "all three are required" say what a file is, and read as rules to
anyone. *Conformance* says they are. The alternative, a MUST in each, makes the
text heavier and leaves the same question for the next sentence that lacks one.
It covers only what a file, path, field or value is. A plain statement about what
someone does, or why, is an explanation.

One sentence doesn't fit: a version that takes in nothing new "doesn't repeat"
its `adapted_from`. Files can't show that nothing was taken, so this becomes
SHOULD NOT.

Reading the normative sections through found one sentence that the new rule would
have turned into an unwanted breach: the root index "holds the entries for the
open months", which is untrue between writing an act and rebuilding. *`index.yaml`*
now says that a missing index, or one that has yet to take in an act, is not a
breach. That keeps what the validator did. The rest of the index is left to #4.

**A warning never changes the verdict.** A validator SHOULD warn of a SHOULD it can
check, and of what may be wrong but can't be told. It may warn of anything else
it thinks useful.

**No verdict is an answer.** A `technes/0.2` workspace is neither valid nor invalid
to a validator for 0.1, and saying either would mislead. The same goes for a
skill checked on its own. It says that it gives no verdict, and names the
version. A command-line tool gives this an exit code of its own.

**The Agent Skills text decides.** `skills-ref` accepts things the specification
rules out, such as metadata values that aren't strings, and refuses things it
doesn't mention. It calls itself a reference library, and the README already
claims to need only the specification. Because that specification has no version
number and a technes version's files can't change, the README names the revision
that `technes/0.1` is defined against: `83021e2`, the one the validator was built
from. Otherwise an edit there could make a shared version invalid with no way to
put it right.

**An undefined frontmatter field is a warning.** The specification lists its fields
and doesn't say that others are refused. Several hosts define fields of their
own, so a breach would refuse skills that work, over a rule nobody wrote.
`skills-ref` refuses them and so may a host, so a warning is worth having.

Alternative considered: *a breach, as `skills-ref` has it.* Stricter skills travel
better. But a skill brought in with such a field would have to be stripped of it,
which changes what it does on the host it was written for.

**An undeclared skill in a workspace is the workspace's fault.** Outside a workspace
it is an ordinary skill, and no rule applies. Inside, acts are about versions,
and a version is a skill that follows the profile. So it is not a version,
just as a malformed file is not an act: an act that names it names a version that
isn't there. Since it isn't a version, its files aren't fixed, and declaring it in
place is allowed.

Alternative considered: *let ordinary skills live there.* Then a person could not
tell which skills have their reasons and can have a standing, which is what a
workspace is for.

**Earlier versions may stay, later ones may not enter.** Files never change, so a
workspace that moves to a later `format` still holds versions that declare the
earlier one. A later version in an earlier workspace could hold rules the
workspace's readers don't know. Versions compare as two integers, so 0.10 is
later than 0.9.

**One skill is checked on its own, wherever it lies.** Looking upward for a
workspace would make the verdict on the same directory depend on where it sits,
and on which validator was used. Someone who wants its references checked gives
the workspace's path, and the report says so.

**`SKILL.md` tells the two apart.** The `workspace` key does so for a program that
walks up looking for its workspace, and stays. But it is also one of the rules a
file can break, so a validator given a path can't rely on it. A directory with a
`SKILL.md` is a skill. One without, and with a `technes.yaml`, is a workspace.

## Risks / Trade-offs

- [A plain sentence somewhere is taken as a rule when it was an explanation] →
  The README is read through for these as part of the change, and any found is
  reworded.
- [A skill passes here and is refused by a host that uses `skills-ref`] → The
  warning says so.
- [The named revision falls behind] → A later version of the profile names a later
  one.
- [An undeclared skill that acts already name can't be put right by declaring it,
  because its digest changes] → Those acts then name other files, which is a
  breach. Validating before sharing catches it, as with any wrong reference.
- [Someone checks a skill directory in a workspace and takes "valid" to cover its
  lineage] → Each version it supersedes is reported as unresolved.

## Open Questions

None.
