## 1. Check the condition

- [x] 1.1 Every item in `cli/SPEC-FEEDBACK.md` says how it was settled, and no issue on
  the repository is open.
- [x] 1.2 `cli/README.md` records the commit the validator was built from, and what the
  builder read.

## 2. The README

- [x] 2.1 The banner: the document declares `technes/0.1`, and the text at tag `v0.1` is
  the declaration.
- [x] 2.2 *Conformance*: which text is declared, and which edits need a new version.
- [x] 2.3 *Status*: how the condition was met, and what is left to later work.
- [x] 2.4 No other passage says that the version is a draft or undeclared.

## 3. Verify

- [x] 3.1 The validator's tests pass with no change to `cli/`.
- [x] 3.2 `openspec validate declare-technes-0-1 --strict`.

## 4. Release

- [x] 4.1 With the maintainer's agreement, tag `v0.1` on the commit that archives this
  change, and push `main` and the tag.
