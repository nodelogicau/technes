# profile-declaration Specification

## Purpose

Lets a reader tell, from a skill's frontmatter alone, that the skill follows technes and which version of the profile it follows.

## Requirements

### Requirement: A skill declares the profile in its metadata
A conforming skill SHALL carry, in its `SKILL.md` frontmatter `metadata`, the key `technes` with a string value naming the profile version it follows, in the form `technes/<version>`. The value SHALL be a string, because Agent Skills restricts `metadata` values to strings.

#### Scenario: A declared skill is read
- **WHEN** a reader parses a `SKILL.md` whose frontmatter has `metadata: {technes: "technes/0.1"}`
- **THEN** it treats the skill as following technes version 0.1

#### Scenario: A skill without the key is read
- **WHEN** a reader parses a `SKILL.md` whose `metadata` has no `technes` key
- **THEN** it treats the skill as an ordinary Agent Skill and applies no technes rule to it

### Requirement: The declaration leaves the skill a valid Agent Skill
Declaring the profile SHALL NOT require any frontmatter field, value or directory that the Agent Skills specification disallows. A conforming skill SHALL pass Agent Skills validation unchanged.

#### Scenario: A conforming skill is validated as an Agent Skill
- **WHEN** a conforming skill is checked with an Agent Skills validator
- **THEN** it passes, and the `technes` key and `technes.yaml` file are ignored as additional metadata and an additional file
