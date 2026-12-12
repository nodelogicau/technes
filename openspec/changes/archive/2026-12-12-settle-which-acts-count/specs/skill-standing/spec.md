## MODIFIED Requirements

### Requirement: Standing changes by appended acts
Standing SHALL be a sequence of acts, each naming the skill version, the new standing (`drafted`, `trial`, `standing` or `retired`), who performed it, and when. Once an act is written it SHALL NOT be edited or removed. An act is written once it is in a history that others read or build on; until then whoever wrote it MAY correct or drop it. A version's current standing SHALL be that of its latest valid act, where a version's acts are those that name both its path and the digest of the files there, and each act's validity is decided in order, against the valid acts before it.

#### Scenario: A version's history is read
- **WHEN** a reader lists the acts for a skill version
- **THEN** it sees every change of standing in order, with its author and time

#### Scenario: The latest act is invalid
- **WHEN** the latest act for a version is invalid
- **THEN** the version's current standing is that of the latest valid act before it

#### Scenario: Two branches are merged
- **WHEN** one branch holds the person's `standing` act for a version, another holds a harness's later `retired` act for it that names no policy, and the two are merged
- **THEN** the `retired` act is invalid, the version is `standing`, and the workspace is still valid

#### Scenario: An act is corrected on its branch
- **WHEN** a harness finds a wrong digest in an act it wrote on a branch that nobody else has used
- **THEN** it may correct or drop the act before the branch is merged

#### Scenario: A version is renumbered before a merge
- **WHEN** a branch renumbers its `v3` to `v4`, and the person had made `v3` `standing` there by their own act
- **THEN** that act is dropped, and `v4` is not `standing` until the person decides again

### Requirement: What the person decided, only the person changes
Once a version has a valid act performed by the person, or under a policy that person set, every later act for that version SHALL also be performed by the person or under a policy that person set, and SHALL name which. A harness SHALL NOT retire, demote or return to use such a version on its own initiative. A validator SHALL report any other later act as invalid, naming it and the latest decision before it.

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

#### Scenario: Several decisions came before
- **WHEN** the person put a version on `trial` and then made it `standing`, and a harness writes a `retired` act for it that names no policy
- **THEN** the report names the `standing` act as the decision it follows

## ADDED Requirements

### Requirement: An invalid act has no effect and is no breach
An act that its author was not allowed to write SHALL be invalid: it SHALL NOT change a version's standing or bind any later act. It SHALL stay in the workspace, and a reader that gives the version's history SHALL mark it. A validator SHALL report it as a warning, and SHALL NOT report the workspace as not valid because of it.

#### Scenario: A workspace holds an invalid act
- **WHEN** a validator checks a workspace whose only fault is a harness's `retired` act that followed the person's decision
- **THEN** it warns about the act, and the workspace is valid

#### Scenario: A harness approves its own version
- **WHEN** a harness writes a `standing` act that names no policy, and a reader lists standing practice
- **THEN** the version is not in the list, and a validator warns about the act

### Requirement: A file that is not a well-formed act does not count
A file under `acts/` that does not have the form of an act, is not at the path its id derives, has a `timestamp` more than 24 hours later than now, or has an id minted two or more months after the current month SHALL NOT be treated as an act. A validator SHALL report it as a breach. It MAY be removed at any time, and SHALL NOT be corrected in place once it is shared. An index rebuild SHALL NOT write the segment of a month that holds such a file.

#### Scenario: An act has no timestamp
- **WHEN** the newest file about a version has `standing: retired` and no `timestamp`
- **THEN** a validator reports a breach, and the version's standing is that of its latest valid act

#### Scenario: A malformed file is removed
- **WHEN** a malformed file has been reported and is removed
- **THEN** the workspace is valid again, and no version's standing has changed

#### Scenario: A clock was a year ahead
- **WHEN** a `standing` act has a `timestamp` a year from now, and the person writes a `retired` act for the same version today
- **THEN** the version is `retired`, and a validator reports the first act as a breach

### Requirement: Standing is for the files it was given to
An act SHALL give standing only to the files whose digest it names. When the files at a version's path no longer have that digest, the act SHALL give them no standing and bind no later act about them, and a validator SHALL report a breach. A reader SHALL NOT present those files as having the standing the act gave.

#### Scenario: A standing version is edited
- **WHEN** a version is `standing` and one of its files is then changed
- **THEN** a reader reports the files there as having no standing, and a validator reports the act as naming other files

#### Scenario: The files are restored
- **WHEN** the changed file is put back as it was
- **THEN** the version is `standing` again and the workspace is valid

#### Scenario: An edited version is put on trial
- **WHEN** a harness changes a `standing` version's files and writes a `trial` act with the new digest
- **THEN** the version is on `trial`, is not `standing`, and the breach is still reported

### Requirement: One standing version is chosen by number
A reader that offers only one of several `standing` versions of a skill SHALL offer the one with the highest version number.

#### Scenario: Two versions are standing
- **WHEN** `v1` and `v2` of a skill are `standing`, and `v1` was made so later
- **THEN** a reader that offers one offers `v2`
