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

### Requirement: Retiring keeps the trace
A `retired` act SHALL leave the version's files, its `technes.yaml` and its earlier acts in place. Retirement sets a skill aside; it SHALL NOT delete it.

#### Scenario: A retired skill is looked up
- **WHEN** a reader looks up a retired version
- **THEN** it finds the files, the reasons and every act, with the latest act `retired`
