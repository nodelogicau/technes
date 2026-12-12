## MODIFIED Requirements

### Requirement: Standing is kept outside the skill
A skill's standing SHALL be recorded in a technes workspace, not in the skill's files. Changing a skill's standing SHALL NOT change any file of the skill. A skill's `technes.yaml` SHALL NOT have a `standing` key.

#### Scenario: A skill is listed
- **WHEN** a skill's standing changes to standing practice
- **THEN** a record is added to the workspace and the skill's digests are unchanged

#### Scenario: A skill claims a standing
- **WHEN** a skill's `technes.yaml` has `standing: standing`
- **THEN** a validator reports a breach, and the key gives the version no standing
