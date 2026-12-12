## 1. The condition

- [x] 1.1 *Status*: say that `technes/0.1` is declared once a validator has been
  built from this text alone and its questions are settled, and that the README
  decides where a validator differs from it.
- [x] 1.2 With the maintainer's agreement, commit, and record that commit as the
  text the validator is built from.

## 2. Set up the build

- [x] 2.1 Ask the maintainer who builds it: a person, a fresh agent session, or
  both.
- [x] 2.2 Create an empty directory outside this repository holding a copy of the
  README at the recorded commit, and nothing else from here.
- [x] 2.3 Write the builder's brief in it: what to build, what may and may not be
  read, and how to record a gap. It explains no rule of the profile.

## 3. Build it blind (in that directory, by the builder)

- [x] 3.1 Go module `github.com/nodelogicau/technes/cli`, MIT licence.
- [x] 3.2 Validate a skill on its own.
- [x] 3.3 Validate a workspace: versions, acts, standing, layout and index.
- [x] 3.4 The JSON report, with digests, standing and lineage.
- [x] 3.5 Tests, including every example in the README, and agreement with
  `skills-ref`.
- [x] 3.6 `SPEC-FEEDBACK.md`, and a `README.md` with the behaviour, what was read,
  and the list of rules that can't be checked.

## 4. Bring it in and compare

- [x] 4.1 Copy the result into `cli/`, without the copy of the README, and with
  the maintainer's agreement commit it as the builder left it.
- [x] 4.2 Turn the scenarios in `openspec/specs/` that concern validation,
  standing or lineage into tests in `cli/`.
- [x] 4.3 Record each disagreement as a fault in the text or in the validator,
  and correct the validator's own.

## 5. Report

- [ ] 5.1 Go through the feedback with the maintainer, and with their agreement
  raise each item as an issue on this repository.
- [x] 5.2 *Status*: name the validator and link to `cli/` and its feedback.
- [x] 5.3 `openspec validate build-validator-from-readme --strict`.
