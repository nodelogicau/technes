## 1. `adapted_from`

- [x] 1.1 *`technes.yaml`*: add `adapted_from` to the table, after `supersedes`.
- [x] 1.2 *Versions*: a new section on skills from elsewhere: what
  `adapted_from` says, how it differs from `supersedes`, its string and list
  forms, and the optional digest, with an example.
- [x] 1.3 *Versions*: its use within a workspace, for a skill based on one that
  stays in use.

## 2. Bringing a skill in

- [x] 2.1 *Versions*: a skill brought in is a new version with its own
  declaration and `technes.yaml`; what happens to its number, its `supersedes`
  and its reasons, and when its name is already taken.
- [x] 2.2 *Versions*: nothing comes with it: no standing, and no staleness from
  a change in the original.
- [x] 2.3 *Versions*: lineage shows the `adapted_from` of every version reached.

## 3. The rest of the README

- [x] 3.1 *Version references*: in a workspace a missing version is an error; for
  a skill checked on its own it is unresolved.
- [x] 3.2 *Serving over MCP*: naming a skill that came from a server, and that a
  host's own approval still applies to it.
- [x] 3.3 *Status*: remove the open question.

## 4. Verify

- [x] 4.1 The worked example's files and digests are unchanged and still match.
- [x] 4.2 The new example parses and follows the rules it illustrates.
- [x] 4.3 `openspec validate settle-skills-from-elsewhere --strict`.
