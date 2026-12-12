## Why

The README says it is an open question how a harness records its own use of a
skill. *episodes* has now [settled it](https://github.com/nodelogicau/episodes/issues/53),
so two passages are out of date. One is also wrong for a tool call made in a
conversation. This is [#7](https://github.com/nodelogicau/technes/issues/7).

## What Changes

- **The note on *episodes*** says how a use is recorded, and that a harness never
  attests an act of its own. It links to the two sections of *episodes* that say
  so.
- **It says which way the citation runs.** An episode doesn't name the skill that
  was used. A version learned from the use cites the episode, in `drawn_from`.
- ***Status*** no longer lists the question. The only ones left are those the
  validator raised.

No rule changes, and neither does what makes a skill or a workspace valid.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The text that changes is informative, and no spec mentions the question.

## Impact

- `README.md`: *episodes*, under *Relation to Other Formats*, and *Status*.
- `cli/`: nothing.
- Issue #7, closed with the maintainer's agreement.
