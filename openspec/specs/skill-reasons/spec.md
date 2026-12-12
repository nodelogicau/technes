# skill-reasons Specification

## Purpose

Gives each skill a way back to its reasons: the claims it rests on and the episodes it was drawn from, named by reference so the skill can be traced to what was learned and what happened.

## Requirements

### Requirement: A skill names its reasons in technes.yaml
A conforming skill SHALL carry a `technes.yaml` file at its root. The file SHALL list, under `rests_on`, references to the claims the skill relies on, and under `drawn_from`, references to the episodes it was learned from. Either list MAY be empty, but the file SHALL be present.

#### Scenario: A skill's reasons are read
- **WHEN** a reader opens a conforming skill's `technes.yaml`
- **THEN** it finds `rests_on` and `drawn_from`, each a list of references

#### Scenario: A declared skill has no technes.yaml
- **WHEN** a validator checks a skill that declares the profile but has no `technes.yaml` at its root
- **THEN** it reports the skill as not conforming

### Requirement: Reasons are references, never copies
Each entry in `rests_on` and `drawn_from` SHALL be a reference, a URI or identifier naming a claim or an episode. The file SHALL NOT carry a claim's statement, an episode's content, or a quote from either.

#### Scenario: A writer records a reason
- **WHEN** a harness records that a skill rests on a claim
- **THEN** `technes.yaml` gains the claim's reference and nothing of its content

### Requirement: A skill points at claims, not at a basis
The profile SHALL NOT describe `rests_on` as a skill's basis or evidence in the particulars sense. A skill is a procedure, not a claim. The rules of thumb it follows are claims, and each carries its own basis.

#### Scenario: The relationship is described
- **WHEN** the README explains `rests_on`
- **THEN** it says that the skill points at the claims it follows, informally, and that a claim's evidence is its own `basis`
