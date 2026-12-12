## Context

Standing practice is the person's. The files show it in one of two ways: an act
names a policy, or its `author` is the person and it has no `harness`. The second
depends on a key being absent, so every way of losing that key turns a harness's act
into the person's decision. Nobody can prove from the files that an act was really
the person's, but a slip in writing it can be caught.

A file that is not an act is a breach, has no effect and may be removed. An act that
isn't its author's to write is a warning, and stays.

## Goals / Non-Goals

**Goals:**
- No slip in writing `source` makes a decision for the person.
- Someone who isn't the person can write a truthful act.
- A harness in a new session can tell which versions are its own.

**Non-Goals:**
- Proof of who performed an act, such as a signature.
- A field that records who wrote a version.

## Decisions

**Close `source`, and only `source`.** Elsewhere an unknown key does no harm, and an
act may usefully say why a trial failed. In `source` it may be the one signal that
matters. `author`, `harness` and `model` at the top of an act are the same slip,
made by losing an indent, so they are refused as well.

Alternatives considered:
- *Warn, and count the act.* The version would be `standing` while the warning waits
  to be read.
- *Close the whole act.* This costs every harmless addition, and the remaining slips
  fail safely: a misspelt `policy` leaves a harness's act with none, so it can't
  decide anything.

**A slip is a breach, not an invalid act.** Nobody can say whose act the file records,
so it can't be judged. It can be put right: the file is removed and the act written
again. The cost is that a person's `retired` act with a slip in it has no effect
until then. The breach says so, and an implementation's own control doesn't make
such slips.

**`model` without `harness` is a slip too.** Counting it as the person's would
contradict the note that their act has no model in between. Counting it as someone
else's would make a contradiction in the file into a judgement about a person.

**By hand, or not.** "Every act the person did not perform directly" was written with
one person in mind. `harness` says that software performed the act. A colleague who
presses the same button as the person writes the same act with their own name, and
it is bound as a harness's is because the `author` isn't `person`.

**The first act is the evidence, and not a rule about validity.** The version's first
act is a SHOULD, is usually written with the version, and has a `source`. A version
is a harness's own when that `source` names the same `harness` and the same `author`,
or none in both. Two people's harnesses can have the same name, so the `author`
counts.

Alternatives considered:
- *Make an act by anyone else invalid.* A merge could put another act first and change
  what later acts are worth. It would also protect nothing the person has decided,
  which the second rule already does.
- *Drop the limit.* Then a harness could set aside what the person wrote by hand and
  hasn't decided about yet.
- *Record the writer in the version.* It would be one more claim nobody can check,
  fixed in the version's digest.

**When the person asks, it isn't on its own initiative.** A harness may then put on
trial or set aside a version that someone else wrote and the person hasn't decided
about. The act names the harness. It still can't make a version `standing`: being
asked in conversation is not the person's act, as the text already says.

## Risks / Trade-offs

- [A harness leaves out `harness` altogether] → Still not detectable, and still a rule
  for writers.
- [Someone wants to record more about a source, such as a session] → They can put it at
  the top of the act, where it is ignored with a warning.
- [A harness's name changes between sessions] → It no longer recognises its versions,
  and asks. That is the safe direction.

## Open Questions

None.
