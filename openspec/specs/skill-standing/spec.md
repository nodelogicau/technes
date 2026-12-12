# skill-standing Specification

## Purpose

Records whether a skill is drafted, on trial, standing practice or retired, and keeps the step to standing practice with the person, following the family's rule of avowal over attribution.

## Requirements

### Requirement: Standing is kept outside the skill
A skill's standing SHALL be recorded in a technes workspace, not in the skill's files. Changing a skill's standing SHALL NOT change any file of the skill.

#### Scenario: A skill is listed
- **WHEN** a skill's standing changes to standing practice
- **THEN** a record is added to the workspace and the skill's digests are unchanged

### Requirement: Standing changes by appended acts
Standing SHALL be a sequence of acts, each naming the skill version, the new standing (`drafted`, `trial`, `standing` or `retired`), who performed it, and when. Acts SHALL be appended and never edited or removed. A version's current standing is that of its latest valid act, where each act's validity is decided in order, against the valid acts before it.

#### Scenario: A version's history is read
- **WHEN** a reader lists the acts for a skill version
- **THEN** it sees every change of standing in order, with its author and time

#### Scenario: The latest act is invalid
- **WHEN** the latest act for a version is invalid
- **THEN** the version's current standing is that of the latest valid act before it

#### Scenario: Two branches are merged
- **WHEN** one branch holds the person's `standing` act for a version, another holds a harness's later `retired` act for it that names no policy, and the two are merged
- **THEN** the `retired` act is invalid and the version is `standing`

### Requirement: Standing practice is the person's act
An act that makes a version `standing` SHALL be performed by the person the harness works for, or under a policy that person set, and SHALL name which. A harness SHALL NOT make a version `standing` on its own initiative.

#### Scenario: A harness tries to list its own draft
- **WHEN** a harness writes a `standing` act with no person as author and no policy named
- **THEN** a validator reports the act as invalid

#### Scenario: A person's policy lists a skill
- **WHEN** a person has set a policy under which skills on trial for a period become standing, and a skill meets it
- **THEN** the act names the policy, and the harness may write it

### Requirement: A harness may draft and try a skill
A harness SHALL be allowed to write `drafted`, `trial` and `retired` acts for versions it wrote, as long as no act by the person or under their policy has been made for that version.

#### Scenario: A harness writes a new skill
- **WHEN** a harness writes a new skill version
- **THEN** it may record it as `drafted`, then `trial`, without the person's act

#### Scenario: A trial fails
- **WHEN** a harness wrote a version, put it on `trial`, and finds that it doesn't work
- **THEN** it may write a `retired` act for it without the person's act or a policy

### Requirement: What the person decided, only the person changes
Once a version has a valid act performed by the person, or under a policy that person set, every later act for that version SHALL also be performed by the person or under a policy that person set, and SHALL name which. A harness SHALL NOT retire, demote or return to use such a version on its own initiative. A validator SHALL report any other later act as invalid, naming it and the decision it follows.

#### Scenario: A harness retires a standing skill
- **WHEN** a version is `standing` by the person's act, and a harness writes a `retired` act for it that names no policy
- **THEN** a validator reports the act as invalid, and the version is still `standing`

#### Scenario: A harness demotes a standing skill
- **WHEN** a version is `standing` under a policy, and a harness writes a `trial` or `drafted` act for it that names no policy
- **THEN** a validator reports the act as invalid, and the version is still `standing`

#### Scenario: A harness revives a skill the person retired
- **WHEN** the person has retired a version, and a harness writes a `trial` act for it that names no policy
- **THEN** a validator reports the act as invalid, and the version is still `retired`

#### Scenario: The person retires a standing skill
- **WHEN** the person writes a `retired` act for a version that is `standing`
- **THEN** the act is valid and the version is `retired`

#### Scenario: A policy retires a stale skill
- **WHEN** the person has set a policy under which a stale skill is retired, and a harness writes a `retired` act for a stale version that names the policy
- **THEN** the act is valid and the version is `retired`

#### Scenario: A standing skill fails in use
- **WHEN** a harness finds that a `standing` version no longer works
- **THEN** it can report this to the person, and write a new version and put it on `trial`, without any act on the standing version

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

### Requirement: Retiring keeps the trace
A `retired` act SHALL leave the version's files, its `technes.yaml` and its earlier acts in place. Retirement sets a skill aside; it SHALL NOT delete it.

#### Scenario: A retired skill is looked up
- **WHEN** a reader looks up a retired version
- **THEN** it finds the files, the reasons and every act, with the latest act `retired`
