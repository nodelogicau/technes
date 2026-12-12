## Why

The README says `drawn_from` is for episodes, and leaves open whether it may
name something no episode records, such as the URL of a conversation. Its own
definition already points to an answer: an episode, in the profile's terms, is
"a record, kept somewhere, of something that happened". A conversation at a
URL is one. The text should say so plainly, say what does *not* belong in the
list, and deal with what admitting ordinary URLs brings: some of them let in
whoever holds them, and a version's files can never be changed to take one out.

## What Changes

- **`drawn_from` names records of what happened, in any form.** An entry may
  name a conversation, a CI run, a pull request or a log entry directly. No
  episodes workspace is needed.
- **It names nothing else.** What was read or believed, such as a manual or a
  rule of thumb, is not something that happened. A skill relies on it through
  a claim, in `rests_on`.
- **The better record is preferred.** Where one happening has several records,
  a writer should name the one that says when it happened and whose record it
  is, and that is likely to last. In the family, that is an episode.
- **A reference opens nothing.** A writer must not put a URL in `technes.yaml`
  that grants access to whoever holds it, such as a share link or a signed
  URL. This covers `rests_on` as well.
- The open question is removed from *Status*.

Validators are unaffected: references stay opaque, and these are rules for
writers.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `skill-reasons`: says what `drawn_from` may and may not name, which record to
  prefer, and that no reference may grant access.

`skill-staleness` is unchanged. A conversation that has been deleted is an
unresolved reference, and that is not staleness.

## Impact

- `README.md`: *Conformance* (the definition of an episode), *`technes.yaml`*,
  *Relation to Other Formats* (episodes) and *Status*.
- No field, file or layout changes, and the worked example and its digests
  stay as they are.
