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
Standing SHALL be a sequence of acts, each naming the skill version, the new standing (`drafted`, `trial`, `standing` or `retired`), who performed it, and when. Acts SHALL be appended and never edited or removed. A version's current standing is that of its latest act.

#### Scenario: A version's history is read
- **WHEN** a reader lists the acts for a skill version
- **THEN** it sees every change of standing in order, with its author and time

### Requirement: Standing practice is the person's act
An act that makes a version `standing` SHALL be performed by the person the harness works for, or under a policy that person set, and SHALL name which. A harness SHALL NOT make a version `standing` on its own initiative.

#### Scenario: A harness tries to list its own draft
- **WHEN** a harness writes a `standing` act with no person as author and no policy named
- **THEN** a validator reports the act as invalid

#### Scenario: A person's policy lists a skill
- **WHEN** a person has set a policy under which skills on trial for a period become standing, and a skill meets it
- **THEN** the act names the policy, and the harness may write it

### Requirement: A harness may draft and try a skill
A harness SHALL be allowed to write `drafted` and `trial` acts for skills it wrote.

#### Scenario: A harness writes a new skill
- **WHEN** a harness writes a new skill version
- **THEN** it may record it as `drafted`, then `trial`, without the person's act

### Requirement: Retiring keeps the trace
A `retired` act SHALL leave the version's files, its `technes.yaml` and its earlier acts in place. Retirement sets a skill aside; it SHALL NOT delete it.

#### Scenario: A retired skill is looked up
- **WHEN** a reader looks up a retired version
- **THEN** it finds the files, the reasons and every act, with the latest act `retired`
