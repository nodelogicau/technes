## MODIFIED Requirements

### Requirement: A file that is not a well-formed act does not count
A file under `acts/` that does not have the form of an act, is not at the path its id derives, has a `timestamp` more than 24 hours later than now, or has an id minted two or more months after the current month SHALL NOT be treated as an act. A validator SHALL report it as a breach. It MAY be removed at any time, and SHALL NOT be corrected in place once it is shared. An index rebuild SHALL NOT write the segment of a month that holds such a file. A file or directory under `acts/` whose name begins with a dot SHALL be passed over: it is neither an act, nor a breach, nor counted.

#### Scenario: An act has no timestamp
- **WHEN** the newest file about a version has `standing: retired` and no `timestamp`
- **THEN** a validator reports a breach, and the version's standing is that of its latest valid act

#### Scenario: A malformed file is removed
- **WHEN** a malformed file has been reported and is removed
- **THEN** the workspace is valid again, and no version's standing has changed

#### Scenario: A clock was a year ahead
- **WHEN** a `standing` act has a `timestamp` a year from now, and the person writes a `retired` act for the same version today
- **THEN** the version is `retired`, and a validator reports the first act as a breach

#### Scenario: An empty acts directory is kept in git
- **WHEN** a new workspace has `acts/.gitkeep` and no acts
- **THEN** the workspace is valid

#### Scenario: A sealed month has a file the system added
- **WHEN** a sealed month's directory holds its acts and a `.DS_Store`
- **THEN** the number of files compared with its `count` leaves out the `.DS_Store`

#### Scenario: An act has the wrong file extension
- **WHEN** `acts/2026-12/` holds an act saved with the extension `.yml`
- **THEN** a validator reports a breach that names the file
