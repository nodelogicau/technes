## 1. `supersedes`

- [x] 1.1 *`technes.yaml`*: update the `supersedes` row: one version reference,
  or a list of two or more.
- [x] 1.2 *Versions*: rewrite the rule on what a new version names: its own
  previous version, and at most one version of each other skill it replaces; a
  `v1` may name only other skills.
- [x] 1.3 *Versions*: the string and list forms, the order of a list, and no
  version named twice.
- [x] 1.4 *Versions*: renaming, merging and splitting, with an example of a
  rename and of a merge.
- [x] 1.5 *Versions*: walking the lineage: every entry is followed, each version
  is reported once, and the walk ends.

## 2. What is not passed on

- [x] 2.1 *Versions*: superseding passes on neither standing nor reasons, within
  a name or across names.
- [x] 2.2 *Versions*: an informative note on the two acts a rename calls for,
  offered to the person together.

## 3. The rest of the README

- [x] 3.1 *Serving over MCP*: a renamed skill is a new skill to a host, and is
  approved afresh.
- [x] 3.2 *Status*: replace the open question on renaming with the one on skills
  from elsewhere.

## 4. Verify

- [x] 4.1 The worked example's files and digests are unchanged and still match.
- [x] 4.2 The new examples parse, and follow the rules they illustrate.
- [x] 4.3 `openspec validate settle-renaming-and-merging --strict`.
