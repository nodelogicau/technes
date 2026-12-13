## ADDED Requirements

### Requirement: A version holds only regular files
A version SHALL hold only directories and regular files, and the path of each file SHALL be valid UTF-8 with no line feed. Paths SHALL be compared as they are, without normalising. A version that breaks this is a breach, has no digest, and is matched by no version reference.

#### Scenario: A version holds a link
- **WHEN** a version that an act names holds a symbolic link
- **THEN** a validator reports the link as a breach, and the act gives the version no standing

#### Scenario: One name is written in two ways
- **WHEN** two copies of a skill differ only in that `café.md` is composed in one and decomposed in the other
- **THEN** their digests differ

### Requirement: Skills in a workspace are kept as versions
Every `SKILL.md` under a workspace's `skills/` SHALL be at `skills/<name>/v<n>/<name>/SKILL.md`, or deeper inside such a version, where it is one of the version's files. A validator SHALL report any other as a breach. Any other file outside a version is not part of the profile: it SHALL NOT be a breach, and a validator SHOULD warn about it unless its name, or that of a directory under `skills/` that holds it, begins with a dot.

#### Scenario: A skill is not in a version
- **WHEN** a workspace has `skills/search-web/SKILL.md`
- **THEN** a validator reports a breach that names the file

#### Scenario: A note lies beside the skills
- **WHEN** a workspace has `skills/README.md` and `skills/.gitkeep`
- **THEN** the workspace is valid, and a validator may warn about the first and not the second

#### Scenario: A version holds an example skill
- **WHEN** a version has a file `examples/hello/SKILL.md` that doesn't declare the profile
- **THEN** the workspace is valid, and the example is not a version

### Requirement: A lineage stops at files that were changed
A reader that gives a version's lineage SHALL NOT follow a reference whose digest is not that of the files at its path, and SHALL say that it stopped there.

#### Scenario: Two versions name each other
- **WHEN** a version was changed after another named it, so that each names the other in `supersedes`
- **THEN** a reader's walk from either one ends, and a validator reports the reference that doesn't match

## MODIFIED Requirements

### Requirement: A version is identified by its path and content
A version SHALL be identified by the skill's path together with a digest of its files, so that two versions of a skill with the same `name` are distinguishable. The digest SHALL cover every file under the version's directory at any depth, hidden files included, except files named exactly `.DS_Store`, `Thumbs.db` or `desktop.ini`. Those are not part of the version: a reader SHALL NOT serve or use them, and a validator SHOULD warn about one.

#### Scenario: Two versions share a name
- **WHEN** a reader compares two versions of a skill whose `SKILL.md` carry the same `name`
- **THEN** their identifiers differ

#### Scenario: A desktop adds a file
- **WHEN** a version is `standing`, and looking at it leaves a `.DS_Store` in its directory
- **THEN** its digest is unchanged, it is still `standing`, and the workspace is valid

#### Scenario: A script leaves compiled code
- **WHEN** running a version's script leaves a `__pycache__` with files in its directory
- **THEN** a validator reports a breach for an act that names the version, until the directory is deleted

#### Scenario: A hidden file is added
- **WHEN** a file `.config` is added to a version that an act names
- **THEN** a validator reports a breach, and the act gives the files there no standing
