## Why

An act is the person's own when its `author` is the person and it names no
`harness`. So a harness's act passes for the person's decision whenever the key
is misspelt, put in the wrong place or left out, and nothing is reported. The text
also has a colleague who acts by hand name a harness they didn't use, and limits a
harness to versions it wrote without saying how anyone can tell. This is
[#5](https://github.com/nodelogicau/technes/issues/5): items 25–28 and 32 of
`cli/SPEC-FEEDBACK.md`.

## What Changes

- **`source` holds `author`, `harness` and `model` and nothing else,** and none of
  them may be at the top of an act. A file that breaks this is not an act.
  **BREAKING**: an unknown key in `source` was ignored.
- **`model` needs a `harness`.** A model acts only through software. A file with one
  and not the other is not an act. **BREAKING**: it counted as the person's
  decision.
- **A validator should warn about any other field the profile doesn't define.** It
  is still ignored, so an act can carry a note.
- **`harness` is for acts that no individual performed by hand.** Someone else who
  acts by hand names themselves as `author`, and no harness.
- **Who wrote a version is a rule for writers.** The `source` of its first act is
  what they go by. A harness leaves other versions alone unless the person asks. A
  validator doesn't check it, and an act that breaks only this rule is valid.
- **Each of the four names is a string that isn't blank,** as the validator already
  has it.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `skill-standing`: what an act's `source` holds, how a writer tells whose version
  it is, and what someone else acting by hand writes.

## Impact

- `README.md`: *`ACT`*, *Whose act it is* and *Status*.
- `cli/`: the validator, its tests, its README, and `SPEC-FEEDBACK.md`.
- Issue #5, closed with the maintainer's agreement.
