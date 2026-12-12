# skill-versions Specification

## Purpose

Keeps each version of a skill fixed, so that what a person approved and what a reason was attached to is what runs, and records how one version replaces another.

## Requirements

### Requirement: A version's files never change
Once a version of a skill is written, none of its files SHALL change, including `SKILL.md` and `technes.yaml`. A change to a skill's instructions, files or reasons SHALL be written as a new version.

#### Scenario: A harness improves a skill
- **WHEN** a harness revises the steps of a skill it wrote
- **THEN** it writes a new version and leaves the existing version's files as they were

#### Scenario: A new reason is found
- **WHEN** a claim newly supports an existing skill
- **THEN** the claim is added in a new version's `technes.yaml`, not to the existing version

### Requirement: A new version names the version it supersedes
A version that replaces another SHALL name it in `technes.yaml` under `supersedes`, by reference. A first version SHALL have no `supersedes`.

#### Scenario: A version's lineage is walked
- **WHEN** a reader follows `supersedes` from the newest version of a skill
- **THEN** it reaches each earlier version in turn and ends at a version with no `supersedes`

### Requirement: A version is identified by its path and content
A version SHALL be identified by the skill's path together with a digest of its files, so that two versions of a skill with the same `name` are distinguishable.

#### Scenario: Two versions share a name
- **WHEN** a reader compares two versions of a skill whose `SKILL.md` carry the same `name`
- **THEN** their identifiers differ
