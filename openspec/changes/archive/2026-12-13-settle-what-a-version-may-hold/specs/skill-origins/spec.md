## MODIFIED Requirements

### Requirement: A version names what it was adapted from
A version copied or adapted from a skill that it does not replace SHALL name that skill in `technes.yaml` under `adapted_from`, by reference. The reference SHALL be a URI or identifier, opaque to a validator, and MAY end in `@sha256:` and the version digest of the original's files. `adapted_from` SHALL be a string when it names one original and a list when it names two or more, and SHALL be absent when there is none. A validator SHALL NOT check an entry against the workspace, even one in the form of a version reference. A version SHOULD NOT name the same version in `adapted_from` and in `supersedes`.

#### Scenario: A skill is copied from a repository
- **WHEN** a writer brings in a skill from a public repository
- **THEN** the new version's `adapted_from` names it by URL, with the digest of the files that were copied

#### Scenario: A skill is made from two others
- **WHEN** a writer makes a skill from parts of two published skills
- **THEN** `adapted_from` is a list naming both

#### Scenario: A skill is based on another in the same workspace
- **WHEN** a writer bases a new skill on `search-web/v3`, which stays in use
- **THEN** the new skill names `search-web/v3` under `adapted_from` and not under `supersedes`

#### Scenario: A validator meets an origin it cannot reach
- **WHEN** a validator checks a version whose `adapted_from` cannot be resolved
- **THEN** it does not report the version as not conforming

#### Scenario: An origin looks like a version that isn't here
- **WHEN** a version's `adapted_from` is a version reference whose path is not in the workspace
- **THEN** a validator does not report it, and the workspace is valid

#### Scenario: A version is both replaced and adapted
- **WHEN** a version has the same version reference in `supersedes` and in `adapted_from`
- **THEN** a validator warns about it, and the workspace is valid
