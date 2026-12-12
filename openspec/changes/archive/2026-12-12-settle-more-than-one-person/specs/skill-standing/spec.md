## ADDED Requirements

### Requirement: A workspace records one person's practice
A technes workspace SHALL record the standing practice of one person, named by `person` in its `technes.yaml`. `person` SHALL name an individual, and SHALL NOT name a team, an organisation, a role or a harness. A version's standing in one workspace SHALL NOT be read as its standing for anyone else.

#### Scenario: Two people use the same skill
- **WHEN** two people each have a workspace holding the same skill, and one makes it `standing`
- **THEN** it is `standing` in that person's workspace, and its standing in the other is unchanged

#### Scenario: A team adopts a skill
- **WHEN** a person has set a policy under which skills their team adopts become standing for them, and the team adopts one
- **THEN** a `standing` act in that person's workspace names the policy, and is valid

#### Scenario: A team adopts a skill and a member has no such policy
- **WHEN** a team adopts a skill, and a member has set no policy about it
- **THEN** the skill isn't `standing` in that member's workspace until they make it so

### Requirement: Anyone else is bound as a harness is
Anyone who writes to a workspace and is not its person SHALL be bound by the rules that bind a harness. They MAY write `drafted`, `trial` and `retired` acts for versions they wrote that the person has not decided about. They SHALL NOT make a version `standing`, or change the standing of a version the person has decided about, except under a policy that person set.

#### Scenario: A colleague retires a standing skill
- **WHEN** a version is `standing` by the person's act, and a colleague writes a `retired` act for it under their own name that names no policy
- **THEN** a validator reports the act as invalid, and the version is still `standing`

#### Scenario: A colleague contributes a skill
- **WHEN** a colleague writes a new version in the person's workspace and puts it on `trial`
- **THEN** the act is valid, and making the version `standing` remains the person's decision

### Requirement: The person of a workspace does not change
Once a workspace holds an act, a writer SHALL NOT change its `person`. Someone who takes over another person's skills SHALL do so in a workspace of their own, bringing the skills in as new versions.

#### Scenario: A workspace is handed over
- **WHEN** one person takes over the work of another, along with their skills
- **THEN** they bring the skills into a workspace whose `person` is themselves, where the skills have no standing until they decide

#### Scenario: The person's URI changes
- **WHEN** the person's account is renamed, so that they have a new URI
- **THEN** the workspace's `person` stays as it was, and their later acts use it as their `author`

#### Scenario: person is edited after a decision
- **WHEN** `person` is changed in a workspace where the previous person made a version `standing` by their own act
- **THEN** a validator reports that act as invalid
