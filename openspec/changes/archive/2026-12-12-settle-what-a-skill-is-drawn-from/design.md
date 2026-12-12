## Context

`drawn_from` is a list of strings that a validator treats as opaque. The
profile defines an episode in its own words, as a record of something that
happened, so that it needs no other format. The *Status* section nevertheless
asks whether something "no episode records" may be named, which uses the word
in the narrower sense of the episodes format. This change removes that
ambiguity.

Three facts shape the answer:

- **Standing alone.** Requiring an object of the episodes format would make the
  profile depend on it, which `standalone-conformance` rules out, and no
  validator could check it.
- **Versions are immutable.** Whatever is written in `technes.yaml` stays, and
  travels wherever the skill is copied or served.
- **A bare URL is a weak record.** It doesn't say when the thing happened or
  whose record it is, its content can change, and it can disappear. The
  episodes format exists to fix exactly that.

## Goals / Non-Goals

**Goals:**
- A harness with no episodes workspace can still say what a skill was learned
  from.
- `drawn_from` keeps one meaning: what happened.
- Admitting URLs doesn't turn skills into a way of leaking access.

**Non-Goals:**
- What `rests_on` may name, beyond the rule on access. The README's definition
  of a claim already covers it.
- Recording which skill another was adapted from. That belongs with the open
  question on renaming and merging.
- How a harness records its own use of a skill, which is episodes' question
  (nodelogicau/episodes#53).

## Decisions

**Any record of something that happened.** The test is what the reference
names, not which format it is in.

Alternatives considered:
- *Only objects of the episodes format.* Couples the profile to another format,
  can't be checked, and leaves a harness without that format writing an empty
  list when it knows very well where the skill came from.
- *Typed entries*, such as `{kind: conversation, ref: …}`. Tells a reader what
  to expect, but makes entries something other than references and invites
  more fields, ending in a second episodes format. Whoever wants a kind, a time
  and a standpoint can record an episode.
- *A separate list for other sources.* Splits one question, "what was this
  learned from?", by storage format, which is not what a reader is asking.

**Documents go through a claim.** A harness often learns a step from a manual.
The manual isn't something that happened. What the harness took from it can be
wrong or go out of date, which makes it a claim, and a claim can be withdrawn.
Put in `drawn_from`, it could never make the skill stale. Reading the manual
did happen, but the skill relies on what it says, not on its having been read.

**Prefer the better record, as a SHOULD.** When a conversation has both a URL
and an episode, the episode says when and whose, and outlasts the URL. A MUST
would put a bare URL out of bounds for a harness that has nothing better, which
is the case this change exists to allow.

**No reference may grant access, as a MUST.** A share link, a signed URL, or a
URL with a token in it gives whoever reads the skill what it points at. A skill
is made to be copied, and an immutable version can't be edited to remove the
link. Retiring the version keeps the file. The rule covers both lists, because
the harm is the same. An ordinary URL that asks the reader to sign in is fine:
it names the record without opening it.

## Risks / Trade-offs

- [Writers stop recording episodes because a URL is enough] → The README says
  what a bare URL lacks, and the SHOULD points the other way.
- [A URL's content changes after the version is written] → Accepted.
  `drawn_from` is a way back, not evidence, and an episode with a hash is there
  for anyone who needs to detect it.
- [A reference discloses something without granting access, such as a private
  project's name in a URL] → Left to the writer's judgement. An identifier that
  means nothing to others can be used instead, and the README says so.
- [Whether a URL grants access can't be checked in general] → It is a rule for
  writers, as several others are. A validator may warn on an obvious case.
- [A writer breaks the rule anyway] → The link is revoked where it was issued.
  Nothing in the profile can take it back, and the README says so.

## Open Questions

None.
