## 1. The README

- [x] 1.1 *`ACT`*: names that begin with a dot are passed over.
- [x] 1.2 *Sharding*: only acts seal a month, and what a breach about a sealed
  month names.
- [x] 1.3 *Sharding*: what to do about late acts, before and after they are
  shared.
- [x] 1.4 *`index.yaml`*: what is behind and what is a breach, and a sealed month
  with no segment.
- [x] 1.5 *`index.yaml`*: what `count` counts, which keys are always there, and a
  segment for a month that isn't sealed.
- [x] 1.6 *`index.yaml`*: when a rebuild may write a segment anew.
- [x] 1.7 *Status*: the number of questions still open.

## 2. The validator

- [x] 2.1 Pass over dotfiles under `acts/` and `index/`, and leave them out of the
  count.
- [x] 2.2 Only acts seal a month and belong in the index.
- [x] 2.3 A segment for a month that isn't sealed is a breach, and so is an index
  file without its lists.
- [x] 2.4 Tests for each new scenario that can be decided from the files.
- [x] 2.5 `cli/README.md`, and how items 34–39 were settled in
  `SPEC-FEEDBACK.md`.

## 3. Verify

- [x] 3.1 The README's example index still checks, and all of the validator's tests
  pass, with and without `skills-ref`.
- [x] 3.2 Each scenario in the deltas can be answered from the README alone.
- [x] 3.3 `openspec validate settle-index-and-acts-directory --strict`.
- [ ] 3.4 With the maintainer's agreement, close issue #4 once this is on `main`.
