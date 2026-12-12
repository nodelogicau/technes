## MODIFIED Requirements

### Requirement: A skill names its reasons in technes.yaml
A conforming skill SHALL carry a `technes.yaml` file at its root. The file SHALL list, under `rests_on`, references to the claims the skill relies on, and under `drawn_from`, references to records of what happened that it was learned from. Either list MAY be empty, written `[]`, but the file and both lists SHALL be present. An entry SHALL NOT be empty or only white space, and a list SHOULD NOT have the same entry twice.

#### Scenario: A skill's reasons are read
- **WHEN** a reader opens a conforming skill's `technes.yaml`
- **THEN** it finds `rests_on` and `drawn_from`, each a list of references

#### Scenario: A declared skill has no technes.yaml
- **WHEN** a validator checks a skill that declares the profile but has no `technes.yaml` at its root
- **THEN** it reports the skill as not conforming

#### Scenario: An entry is blank
- **WHEN** `rests_on` has an entry that is only spaces
- **THEN** a validator reports a breach

#### Scenario: An entry is repeated
- **WHEN** `rests_on` names the same claim twice, and nothing else is wrong
- **THEN** a validator may warn, and the skill is valid
