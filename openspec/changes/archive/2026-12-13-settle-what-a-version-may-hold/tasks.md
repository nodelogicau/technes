## 1. The README

- [x] 1.1 *Version references*: the three files that are not part of a version, and
  that every other file counts.
- [x] 1.2 *Version references*: only regular files with UTF-8 paths, and what it means
  to have no digest.
- [x] 1.3 *Versions*: what may be under `skills/`, and that running a skill shouldn't
  write into its version.
- [x] 1.4 *Renaming, merging and splitting*: where a walk stops.
- [x] 1.5 *Skills from elsewhere* and *Conformance*: `adapted_from` isn't checked
  against the workspace, and naming one version in both fields.
- [x] 1.6 *`technes.yaml`*: a validator may warn about a reference that looks as if it
  grants access.
- [x] 1.7 *Status*: every question is settled, and the version isn't declared yet.

## 2. The validator

- [x] 2.1 Leave the three files out of the digest, and warn about them.
- [x] 2.2 Pass over names that begin with a dot under `skills/`, outside a version,
  and still report a `SKILL.md` there.
- [x] 2.3 Warn about one version in both `supersedes` and `adapted_from`.
- [x] 2.4 Warn about a reference that looks as if it grants access, without repeating
  it.
- [x] 2.5 Tests for each new scenario that can be decided from the files.
- [x] 2.6 `cli/README.md`, and how items 10, 13, 14, 15, 18 and 19 were settled in
  `SPEC-FEEDBACK.md`.

## 3. Verify

- [x] 3.1 The README's digests still check, and all of the validator's tests pass, with
  and without `skills-ref`.
- [x] 3.2 Each scenario in the deltas can be answered from the README alone.
- [x] 3.3 `openspec validate settle-what-a-version-may-hold --strict`.
- [x] 3.4 With the maintainer's agreement, close issue #6 once this is on `main`.
