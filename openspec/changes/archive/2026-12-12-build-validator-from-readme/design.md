## Context

The README was written alongside `openspec/`, by the same people and agents, in
sessions where every decision was argued out. Anyone who was there fills gaps in
the text without noticing. Small scripts already checked some rules during
drafting (standing, lineage, digests), but their author knew what the rules were
meant to say, so they tested the rules and not the text.

The family's tools are written in Go, each with a `SPEC-FEEDBACK.md`, and so far
each has a repository of its own: `episodes-cli` and `intentions-cli`.

## Goals / Non-Goals

**Goals:**
- Find out where the text can't be followed without asking its authors.
- Leave behind a validator that is useful in itself.

**Non-Goals:**
- A full command-line tool. Writing comes later.
- A conformance suite for other implementers. The comparison may grow into one.

## Decisions

**One repository.** The validator lives here, in `cli/`, unlike the sibling
tools. Until 0.1 is declared most findings will change the README and the
validator together, and one repository lets one change and one commit do both.
There is one small command and no release planned, so a second repository would
mostly add upkeep. `cli/` is a Go module of its own,
`github.com/nodelogicau/technes/cli`, with its own MIT licence, so it can be
moved out later with its history. That becomes worth doing if it grows into a
full tool with releases of its own.

Alternative considered: *a `technes-cli` repository from the start*, as the
siblings have. It shows more plainly that the README is the authority, which
*Status* can say instead, and gives the tool its own version tags, which nothing
needs yet.

**Build it blind.** The builder gets two documents: `README.md` at a recorded
commit, copied into an empty directory outside this repository, and the Agent
Skills specification. Not
`openspec/`, not the git history, not the sibling formats' READMEs, whose rules
on sharding and indexes are close enough to fill a gap without anyone noticing.
For an agent this means a fresh session that starts in that directory, not in
this repository, with no memory of this project.

**Bring it in before comparing.** The finished code is copied into `cli/` and
committed as the builder left it, so the history shows what the text alone
produced. The comparison and its corrections follow in later commits. The copy
of the README is left behind, since a second copy here would drift; `cli/`
records the commit instead.

Alternatives considered:
- *Build it in the session that wrote the README.* Quickest, and it would prove
  only that the author understands the author.
- *Have someone read the README critically.* Finds unclear sentences, but misses
  what only shows up when code has to do one thing or the other.

**Decide, record, carry on.** When the text doesn't say, the builder picks the
most natural reading, writes an item in `SPEC-FEEDBACK.md`, and continues.
Stopping to ask would hide the gap behind an answer. The items are the main
product, and the code is how they are found.

**Compare afterwards, with scenarios the builder didn't see.** The scenarios in
`openspec/specs/` say what was meant. Each that concerns a validator, or a
version's standing or lineage, becomes a test in `cli/`. A
disagreement the builder had already recorded is a known gap. One nobody
recorded is the more valuable kind: the text misled them without seeming to.

**Validate only, but report what was worked out.** The command is

    technes validate [path] [--json]

and it takes a skill directory or a workspace. Besides breaches and warnings,
the JSON report gives each version's digest, its current standing, its invalid
acts, and what it supersedes and was adapted from. Checking acts means working
these out anyway, and reporting them lets the comparison cover what a reader
must do as well as what a validator must. It exits 0 when there is no breach,
and otherwise with a code of its own.

**Say what it doesn't check.** Many rules are for writers only, such as not
naming a policy the person didn't set. The validator's README lists each rule
it can't check, so that a clean report isn't read as more than it is. Making
that list is also a test of the text: a rule whose checkability is unclear is a
finding.

**Go, and no library that knows the family.** It matches the sibling tools and
runs as one binary. Their packages are not imported, for the same reason their
READMEs aren't read. Agent Skills rules are implemented from that
specification, and its reference validator, `skills-ref`, is used only in tests,
to check that the two agree.

**The builder describes the behaviour.** What the validator reports, its JSON and
its exit codes are documented by the builder in `cli/README.md`. Specifying them
here first would put the authors' reading in front of the builder.

## Risks / Trade-offs

- [An agent builder comes from the same family of models as the README's
  author, and may fill gaps the same way] → Blindness removes the session's
  knowledge, not shared habits. The comparison catches some of it. A builder
  who is a person, or a different model, would test the text harder, and is
  worth having if one is available.
- [The builder finds `openspec/` anyway, since this repository is public] → The
  instructions say not to look, and `cli/README.md` records what was read. This rests on the builder's honesty.
- [With the validator beside the README, its behaviour may be taken for the
  rule] → *Status* and `cli/README.md` both say that the README decides, and
  that where the two differ the validator is wrong or the text needs a change.
- [Findings reopen decisions that were settled] → That is what they are for.
  Each goes through a change of its own.
- [The validator follows a text that then changes] → It names the commit it was
  built from, and follows the README from there, as episodes-cli did.

## Open Questions

- Who builds it: a person, a fresh agent session, or both? The change works with
  any of them, and the maintainer chooses at task 2.1.
