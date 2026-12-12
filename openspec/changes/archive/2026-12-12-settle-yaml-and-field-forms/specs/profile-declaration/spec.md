## MODIFIED Requirements

### Requirement: A skill declares the profile in its metadata
A conforming skill SHALL carry, in its `SKILL.md` frontmatter `metadata`, the key `technes` with a string value naming the profile version it follows, in the form `technes/<version>`, where `<version>` is two decimal integers without leading zeros, joined by a dot. The value SHALL be a string, because Agent Skills restricts `metadata` values to strings.

#### Scenario: A declared skill is read
- **WHEN** a reader parses a `SKILL.md` whose frontmatter has `metadata: {technes: "technes/0.1"}`
- **THEN** it treats the skill as following technes version 0.1

#### Scenario: A skill without the key is read
- **WHEN** a reader parses a `SKILL.md` whose `metadata` has no `technes` key
- **THEN** it treats the skill as an ordinary Agent Skill and applies no technes rule to it

#### Scenario: A version has a leading zero
- **WHEN** a skill declares `technes/0.01`
- **THEN** a validator reports a breach
