## 1. The README

- [x] 1.1 *Conformance*: what a breach is and what a warning is, and that a plain
  statement of form in a normative section is a rule.
- [x] 1.2 *Conformance*: a validator follows the rules for readers, and gives no
  verdict on a version of the profile it doesn't implement.
- [x] 1.3 *Conformance*: a directory with a `SKILL.md` is checked as a skill, on
  its own wherever it lies, and otherwise one with a `technes.yaml` as a
  workspace.
- [x] 1.4 *Declaration*: the Agent Skills text decides, at a named revision, and an
  undefined frontmatter field is a warning. *References* names the revision.
- [x] 1.5 *Declaration*: every skill in a workspace declares the profile, and one
  that doesn't is not a version.
- [x] 1.6 *`technes.yaml` at the workspace root*: versions of the profile a
  workspace may hold, and how they compare.
- [x] 1.7 *Skills from elsewhere*: SHOULD NOT repeat `adapted_from`. *Version
  references*: a skill given by its own path.
- [x] 1.8 Read the normative sections through for plain statements that would now
  be rules and aren't meant to be, and reword them.
- [x] 1.9 *Status*: the number of questions still open.

## 2. The validator

- [x] 2.1 An undefined frontmatter field is a warning.
- [x] 2.2 An undeclared skill in a workspace is a breach and not a version.
- [x] 2.3 A later declaration in a workspace is a breach, and no verdict for a
  skill on its own that declares a version it doesn't implement.
- [x] 2.4 Tell a skill from a workspace by `SKILL.md`.
- [x] 2.5 Tests for each new scenario, and changes to those that expected
  otherwise, the agreement with `skills-ref` included.
- [x] 2.6 `cli/README.md`, and how items 1–6, 16 and 17 were settled in
  `SPEC-FEEDBACK.md`.

## 3. Verify

- [x] 3.1 The README's examples still check, and the validator's tests pass, with
  and without `skills-ref`.
- [x] 3.2 Each scenario in the deltas can be answered from the README alone.
- [x] 3.3 `openspec validate settle-what-a-validator-checks --strict`.
- [ ] 3.4 With the maintainer's agreement, close issue #2 once this is on `main`.
