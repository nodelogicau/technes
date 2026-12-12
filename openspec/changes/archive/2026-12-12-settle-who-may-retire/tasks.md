## 1. Standing

- [x] 1.1 *Whose act it is*: define a decision (the person's own act, or an act
  under their policy), and state both rules: a `standing` act is a decision,
  and after a valid decision every later act for the version is one.
- [x] 1.2 *Whose act it is*: a harness may write `drafted`, `trial` and
  `retired` for versions it wrote that the person has not decided about.
- [x] 1.3 *Whose act it is*: what a validator reports, naming the invalid act
  and the decision before it.
- [x] 1.4 *Whose act it is*: an informative note on what a harness does when a
  standing skill fails: stop, tell the person, draft and try a new version.
- [x] 1.5 *Current standing*: the latest valid act, with validity decided in
  order; history still shows every act, marking the invalid ones.
- [x] 1.6 *Retirement*: a version the person retired returns to use only by a
  decision.

## 2. The rest of the README

- [x] 2.1 *Staleness*: no act because of staleness, except under a policy.
- [x] 2.2 *`index.yaml`*: a reader that relies on a version's standing reads
  that version's acts, which the index helps it find.
- [x] 2.3 *Relation to Other Formats*, intentions: bring the comparison into
  line with the rule on undoing.
- [x] 2.4 *Design Principles*: the person's decision holds until they change it.
- [x] 2.5 *Status*: remove the open question.

## 3. Verify

- [x] 3.1 The README's example acts are still valid when read in order.
- [x] 3.2 Each scenario in the `skill-standing` delta can be answered from the
  README text alone.
- [x] 3.3 `openspec validate settle-who-may-retire --strict`.
