## 1. The README: which acts count

- [x] 1.1 *`ACT`*: what makes a file an act (its form, its place, a `timestamp`
  no more than a day ahead), that anything else is a breach and may be removed,
  and that it isn't corrected in place.
- [x] 1.2 *`ACT`*: an act is written once it is shared; until then its writer may
  correct or drop it.
- [x] 1.3 *Current standing*: a version's acts name both its path and the digest
  of the files there. Acts about other files give no standing and bind nothing.
- [x] 1.4 *Current standing*: what a history shows for each kind, and the highest
  number where a reader offers one version.
- [x] 1.5 *Whose act it is*: an invalid act is a warning, names the latest
  decision before it, and leaves the workspace valid.

## 2. The README: the rest

- [x] 2.1 *Versions*: when a version is written, and the note on renumbering: the
  person's own acts about the old files are dropped, not rewritten.
- [x] 2.2 *Version references*: a digest that differs means that the files changed
  or the reference was wrong, and is a breach either way.
- [x] 2.3 *Sharding*: the limit on a `timestamp`, and late acts given new ids.
- [x] 2.4 *`index.yaml`*: a rebuild doesn't write the segment of a month that
  holds a file that isn't an act.
- [x] 2.5 *Status*: the number of questions still open.

## 3. The validator

- [x] 3.1 Report an invalid act as a warning, and a `timestamp` more than a day
  ahead as a breach.
- [x] 3.2 Change the tests that expected a breach, and add one for each new
  scenario that can be decided from the files.
- [x] 3.3 `cli/README.md`: that it now follows `../README.md`, and what changed.
- [x] 3.4 `SPEC-FEEDBACK.md`: say how items 20–24 and 29–31 were settled, keeping
  the items as written.

## 4. Verify

- [x] 4.1 The README's example acts and digests still check, and the validator's
  tests pass.
- [x] 4.2 Run the validator on a merge of two branches like the one in the
  design: a warning, exit code 0, and the person's decision in force.
- [x] 4.3 Each scenario in the deltas can be answered from the README alone.
- [x] 4.4 `openspec validate settle-which-acts-count --strict`.
- [ ] 4.5 With the maintainer's agreement, close issue #1.
