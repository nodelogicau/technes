## MODIFIED Requirements

### Requirement: A version's files never change
Once a version of a skill is written, none of its files SHALL change, including `SKILL.md` and `technes.yaml`. A change to a skill's instructions, files or reasons SHALL be written as a new version. A version is written once it is in a history that others read or build on; until then whoever wrote it MAY change it.

#### Scenario: A harness improves a skill
- **WHEN** a harness revises the steps of a skill it wrote
- **THEN** it writes a new version and leaves the existing version's files as they were

#### Scenario: A new reason is found
- **WHEN** a claim newly supports an existing skill
- **THEN** the claim is added in a new version's `technes.yaml`, not to the existing version

#### Scenario: A draft is revised on its branch
- **WHEN** a harness revises a version that is only on its own branch
- **THEN** it may change the version's files, and corrects or drops its own acts that name the old digest
