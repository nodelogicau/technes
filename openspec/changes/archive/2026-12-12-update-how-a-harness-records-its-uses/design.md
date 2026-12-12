## Context

The README's note on *episodes* is informative. It says that a use which left a
tool call or a log can be a reference episode, and that whether a harness may
attest one that left nothing is open. *episodes* now says, in
[When an episode is recorded](https://github.com/nodelogicau/episodes#when-an-episode-is-recorded)
and [Self-attested acts](https://github.com/nodelogicau/episodes#self-attested-acts):

- a use whose record lives elsewhere, such as a CI run, is a reference episode;
- a tool call in a conversation is one inline episode holding the call and its
  result, and recording it is optional;
- only a person attests an act, so a harness never does;
- what a harness says about a use is an episode that records that it said so;
- the episode doesn't name the skill.

## Goals / Non-Goals

**Goals:**
- The README agrees with *episodes* as it stands.

**Non-Goals:**
- A rule here about recording uses. That belongs to *episodes*.
- Any change to `drawn_from`, whose entries stay opaque.

## Decisions

**Say it briefly and link.** Replace the last paragraph of the note with:

> How a harness records its own use of a skill is for episodes to say, under
> [When an episode is
> recorded](https://github.com/nodelogicau/episodes#when-an-episode-is-recorded).
> A use with a record elsewhere, such as a CI run, can be a reference episode. A
> tool call in a conversation can be an inline one that holds the call and its
> result. A harness
> [never attests](https://github.com/nodelogicau/episodes#self-attested-acts) an
> act of its own: if a use left no record, an episode can show only that the
> harness said it happened. None of these names the skill that was used. A
> version learned from the use cites the episode, in `drawn_from`.

Alternative considered: *only link.* Then a reader who wants to know what to put in
`drawn_from` after a trial has to read another format first.

**"Can", not "is".** Recording a use is optional in *episodes*, and this section
places no requirement on it.

**Remove the bullet from *Status*, and its lead-in.** Nothing replaces it.

**No spec change.** The specs say only that this text is informative, which it
stays. A requirement written to give the change a delta would be one nobody needs.
So `openspec validate` on the change reports that it has no deltas, and it is
archived without a sync, as OpenSpec provides for changes to documentation.

## Risks / Trade-offs

- [*episodes* changes its answer, and this summary is out of date again] → It is
  informative and says whose question it is. The links lead to the current text.

## Open Questions

None.
